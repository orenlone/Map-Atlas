# Required map painting workflow

The owner explicitly requested this note so the approved method is not lost between turns or agents.

## Approved style references

- [Finished Vael reference](talon-try-1-no-border.png).
- [Earlier successful second painting pass](the-vael-continent-landscape-v3-improved-test.png).

The earlier second-pass prompt was exactly `keep the exact same map but improve it`. The owner attributes the more refined painting and color to this resubmission, rather than a single generation with a long style prompt.

## Current required sequence

1. Establish the map from the correct geography/location guide, with closer framing where requested and the complete shoreline visible.
2. Correct continent scale first: tiny settlement marks, no enormous houses, cities or towers. Keep features in the same locations. Finer terrain rendering is not permission to enlarge settlements.
3. Resubmit the rendered image to Vertex, landscape native 4K, using this exact prompt:

   `no frame, no north star, no text or labels, keep everything in the image the same but improve it.`

4. Inspect the actual result against the approved Vael painting for color, dimensional shading, fine texture and small settlement scale. The improvement pass can enlarge architecture again: if that happens, follow with a targeted architecture-scale cleanup while retaining the improved terrain and color. At continental scale individual buildings can be invisible; the separate key preserves their locations. Remove accidental text or decoration with a narrow follow-up if required. Preserve all versions.
5. After the clean masters are ready, use Python to create transparent key-circle overlays and separate keyed PNG exports. Verify the source image hashes and that pixels outside the overlays are unchanged. Export the location list as Markdown and CSV, grouped by continent and key.

Clean art must have no frame, compass/north star, text, labels, title or scale bar. Do not mistake a smaller preview for the full-resolution master. All current masters are expected at 5056 x 3392.

## Current priority

The current request is a full-resolution refinement of the finished Vael, corrected Avarra and Serevain maps to accompany the liked Nacre Crown result. Use the latest finished source versions listed below and retain their geography. Earlier decoration-removal, closer-map and Python-key batches are completed historical records; their outputs remain retained. No Lore Catalog ingestion is authorized.

### Finished-map full-resolution refinement

The owner likes the full-resolution improvement of `nacre-crown-wild-color-v3-improved.png` and requests the same treatment for the finished Vael, corrected Avarra and Serevain maps. Submit each actual full-resolution PNG without thumbnailing or JPEG recompression, using the same exact improvement prompt and native landscape 4K output. Save separate versions and preserve all finished sources. This refines painted detail at 5056 × 3392; it does not claim a larger pixel grid than the already-4K source. Preserve geography, colors, small sites, Avarra's connected southeast and absence of text/frame/compass. Nacre itself does not require another render in this batch.

## Comparison and scale correction recorded from owner feedback

The finished Vael reference has stronger warm/cool color separation, deeper shaded stone and forests, finer ink texture and a more finished painted surface than the earlier single-pass closer Nacre image. The explicit improvement pass is therefore required for the new continent masters, rather than treating one long generation prompt as sufficient.

Towns and location artwork must also be corrected BEFORE improvement: at continental scale settlements are minute roof specks, not village scenes or enormous individual structures. Keys will identify small sites. The correction batch reduces the prior oversized built symbols while preserving their geographic points, terrain and shorelines.

## Color correction from owner review

The owner rejected the muted, nearly monochrome Avarra palette. Do not interpret painted fantasy style as a requirement for earth tones. Use clearly different local hues for water, forests, marsh, meadow, exposed rock and flowering vegetation, with rich color and warm/cool separation. Avarra version 3 is a fresh generation from the analytical wireframe rather than another recoloring of the old painting; its actual rendered image then receives the required improvement pass. Retain the small continental settlement scale.

For the new Vael alternate edit, use the exact original `talon-try-2.png`, preserving its own artwork while removing frame and North Star and refining pixelated detail at native 4K. Do not substitute the earlier talon-try-1 image.

## Nacre Crown wilderness correction

The owner requires wild Dungeons & Dragons terrain rather than farmland. Remove crop plots, plowed rows, orderly orchards, artificial agricultural terraces and field grids from the Nacre map. Replace them with organic cloud woodland, wild meadow, heath, rock and natural slopes. Keep the existing silhouette and major topography. Use rich varied color and resubmit the actual revised image for the improvement pass. Do not let that pass restore agriculture or enormous architecture. Preserve every version.

## RPG playability, terrain and drainage: required design checks

- Design places for playable journeys and small stories. Major areas need connected land, reachable entrances and usable walking routes. Decorative complexity is not a substitute for explorable terrain.
- Do not automatically scatter coastal micro-islands, dense marsh mazes or many river barriers across a region. Preserve deliberately approved central river-island divisions, but use broad continuous land where overland adventuring is intended.
- Relate rivers to slope, watershed and an understandable outlet. A delta is a specific terrain choice, not a default coastline decoration. Do not invent a sprawling delta where it conflicts with the intended topography and gameplay. In Avarra's southeast the owner explicitly rejects the previous delta.
- Preserve rich, varied fantasy color; avoid muted monochrome earth tones. Wild areas use natural woodland, heath, meadow and rock rather than default farmland or orchard grids.
- Landmarks stay tiny at continental scale. A cave entrance, ruins, bone yard or cemetery is a small adventure site, not a continent-sized icon. Do not create huge individual houses or settlements for readability; use separate Python keys when requested.

### Avarra southeast: owner-directed revision

The approved base is `avarra-from-scratch-v3-final.png`; its color and most of its geography are liked. Replace the WHOLE fragmented southeast shore and eastern marsh-maze projection with connected hilly coastal country, joined to the mainland. Fill the countless little channels and micro-island gaps; retain simple appropriate river outlets, a few natural bays and a legible coast. Preserve the central islands and their major dividing channels. Do not erase the central islands to solve the coastal problem.

The new southeast hills contain four distinct, accessible small sites: a cave entrance in a rocky slope, ruins on a low ridge, a bone yard in a sheltered hollow, and a cemetery on dry ground. Thin winding paths connect them to usable mainland routes. Keep their painted marks tiny. Preserve the approved palette, style, framing and the rest of Avarra. Then resubmit the actual revised image for the exact required improvement pass, checking that it does not recreate the delta or enlarge the sites. Earlier delta instructions and analytical guide details are superseded for this southeast region. Preserve all versions.

## Current style consistency correction: subtle Nacre variant only

The owner clarifies that the issue is Nacre's photorealism beside The Vael's visible illustrated line drawing. Avarra and Serevain fit between them and are fine. Try the opposite approach: gently reduce Nacre's photorealism rather than making The Vael photorealistic. The owner repeatedly emphasizes that this is NOT a huge shift and can be requested simply as keeping the same map but making it "not photorealistic". Preserve existing color, dimensional shading, detail and geography; avoid swinging to a flat cartoon or heavy outline style. This latest direction supersedes the proposed additional Vael restyle. Preserve the liked photorealistic Nacre as well as the subtle variant.
