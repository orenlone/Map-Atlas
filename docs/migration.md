> Historical migration report (2026-11-30/2026-12-01). It records that migration, not current unresolved work. Current geography and subsequent corrections are in the active layouts, register and atlas-consistency-audit.md.

# Metadata migration plan: The Vael, Avarra, Serevain and The Nacre Crown

Prepared 2026-11-30. **Status: migration executed; historical plan and source inventory follow.**

> **Migration executed 2026-11-30 with owner approval.** The source-discovery plan below is retained as historical planning, including its former approval boundary. Current entry points are README.md and config\atlas-config.json. Copy results are recorded in manifests\metadata-migration.json; world-only extracts are recorded in manifests\world-extracts.json and manifests\active-world-derivatives.json. No failed artwork or canonical catalog records were copied. ../Map-App remains the map-creation application.


Only this document and its containing documentation directory are being created for this task. No source metadata, artwork or scripts have been copied into this workspace. No image-generation, compiler, catalog ingestion or catalog-build operation is authorized by this plan.

## 1. Scope and latest owner directions

- Organize the material using the names **The Vael, Avarra, Serevain and The Nacre Crown**. Do not infer their physical scale from legacy classifications. New prose and folder names use their names or refer to them collectively as the four named lands.
- Preserve the lore, locations, biomes, physical geography, cultural context, transport network, location identifiers, marker coordinates, layout data, palettes and management inputs used to create maps and manage places.
- Failed painted maps and their previews are **not** a preservation requirement. Do not copy entire artwork directories. Older instructions to preserve every generated painting are superseded by the owner's current direction.
- **Vey's adventure data is excluded:** no adventure setting bibles, room dossiers, encounter rosters, puzzle resolutions, quest plots or adventure-specific NPC material from that project. A shared world-geography source may record an existing landmark's position; this does not authorize importing its adventure.
- The Lore Catalog is available as a **read-only external source**, particularly for NPC identities and their relationships to locations and factions. Do not edit, ingest, build, migrate or reorganize that repository. Identifying a catalog source does not authorize cloning its records.
- Copying the sources identified here must wait for the owner's approval. This plan does not authorize deleting originals, changing canon, choosing replacement artwork, executing historical generation scripts or resolving every historical contradiction.

Legacy filenames and literal paths below are reproduced exactly so they remain findable. Their old naming does not establish the preferred terminology for the new atlas.

## 2. Current state and the main migration gap

The main narrative is still in `C:\temp-new-content\Severed_Valleys_World_Plan_Draft.md`. Detailed world-setting sources also remain under `C:\Work\DungeonDraft\Maps`. These narrative sources were **not** included in the earlier technical consolidation.

`../Map-App` currently holds the copied technical subset: three geometry datasets, crop and image-provenance records, marker records, six diagram images, five adapted renderers, a style crop, configuration, palette documentation and verification tools. Its inventory contains 19 copied inputs, not a complete lore collection.

Folders named `Rejected` contain substantial unique **text and structured data** as well as unwanted paintings. The folder label is not a reason to discard its metadata. Conversely, a file in `Chosen` is not sufficient evidence that its geography, lore or style has final approval.

## 3. Primary shared lore and location register

**Source:** [C:\temp-new-content\Severed_Valleys_World_Plan_Draft.md](C:/temp-new-content/Severed_Valleys_World_Plan_Draft.md)

This is the main un-ingested working proposal. It holds physical and cultural descriptions, named hubs, travel infrastructure, required existing locations and individual small-location premises. It is not 140 finished adventures or 140 standalone synopsis files.

| Information | Source navigation |
|---|---|
| Relative positions, connections and biome descriptions | Line 14 onward |
| Outlines, relief, drainage and topographic explanations | Lines 24–54; outline rows at 28–34 |
| Cultural distribution, migration and history | Line 56 onward |
| Demographic and naming guidance | Line 78 onward |
| Seven hub descriptions and story premises, H1–H7 | Lines 86–100 |
| Airship principles, terminal register and routes | Line 102 onward |
| Adventure-specific transport availability model | Line 202 onward; retain world travel principles without importing excluded adventure plots |
| Required existing locations and their world context | Line 214 onward; filter excluded adventure details during any later extraction |
| Small playable locations S001–S140 | Line 237 onward |
| Continuity and review notes | Line 535 onward |
| Previously used world-context references | Line 551 onward; references do not authorize catalog changes |

Verified register sizes are **7 hubs, 140 small places, 16 airship terminals T01–T16, and 18 routes**. Earlier discovery documentation understated the terminal count as 15. The seven hubs and broad geographic regions are not counted among the 140 small places. Required-location rows overlap existing identifiers and must not simply be added to the count again.

The overall named-NPC design target is **85% nonhuman / 15% human**. This is a world-roster target, not a rule that every settlement must have identical demographics. Preserve the cultural reasons for communities rather than assigning species randomly.

### The Vael

- Hubs: **H1 Eagle's Nest** and **H2 Ilyrath**.
- Small places: **S001–S040**, beginning at lines 241 and 283.
- Physical material: northern alpine and glacial country; forested valleys and lower living country; western woodland/basin geography; eastern coastal forest; a small eastern adventure district; local necrotic disturbance rather than a naturally dead landmass.
- Required world locations include Talon Outpost, Needlewash Gorge, Elen-Solaar, Elven Highland Meadow, West Ravine Gate, the Drowned March, Vael-Solaar, Sanctuary of the Broken Vigile, the Shrouded Switchbacks, Iron Canopy Outpost, the Ghost Woods, Old Ada-Rell Estate and Spore-scarred Logging Camp.
- Eagle's Nest is a connected mountainside trading hub, with multiple approaches and a north–south road, overlooking a ravine that eventually reaches the gorge. Talon Outpost lies north of the T-junction. Do not restore the ornamental isolated-mountain/bridge interpretation.
- Keep Blackwood Basin's established regional existence without making its frontier presentation the template for these new high-fantasy places.

### Avarra

- Hubs: **H3 Dawnmere** and **H4 Bellwater**.
- Small places: **S041–S080**, beginning at lines 325 and 367.
- Physical material: western position relative to The Vael; Sedge Neck connection; river plains, woodland ridges, waterland communities and approved central river-island divisions.
- The southeast amendment replaces the fragmented coastal maze with **connected wild coastal hills**, wooded ridges, rocky slopes, simple drainage outlets and usable overland paths. Preserve the approved central divisions; do not interpret this as removing every island.
- The amendment adds four small, accessible descriptive sites: a cave entrance, ruins, bone yard and cemetery. They are not automatically named settlements or large map icons.
- The shared narrative and older geometry still contain superseded southeastern marsh/delta descriptions. Copying their source text must not silently reapprove those instructions.

### Serevain

- Hubs: **H5 Khar Dorum** and **H6 Embercrown**.
- Small places: **S081–S120**, beginning at lines 409 and 451.
- Physical material: southern position relative to The Vael; western escarpment and wetter slopes; elevated snow and mountain water; sheltered dry uplands; old volcanic eastern ridges; cool basalt cavern margins and inhabited underground routes.
- Cultural material includes dwarven and deep-gnome mountain communities, orc civic/water institutions, dragonborn house histories and inhabited drow cavern margins. Preserve the actual source explanations rather than treating occupations as species defaults.
- Lavender on its geographic guides means **inhabited subterranean margins**, not surface blight or an evil territory.

### The Nacre Crown

- Hub: **H7 Lumenreach**, with the proposed Hall of Recovered Arts as the DFA's future home. That institutional history remains a proposal, not a completed faction/NPC rewrite.
- Small places: **S121–S140**, beginning at line 493.
- Physical material: an offshore crescent landmass; eastern rock spine and sea cliffs; cloud forest; sheltered inner shelves; steep short drainage and cisterns; limited level ground and airship receiving ledges.
- Airship access does not imply a safe sea harbor. Preserve the distinction between an illustrated landing platform and a port.
- The required landscape is wild high-fantasy terrain. The previously generated extensive farmland, planted rows and orchard grids were rejected; old prompts mentioning them are historical instructions, not a current surface-use requirement.

## 4. Existing world-setting and regional sources

These are external source documents, not yet copied into the new atlas.

| Source | Useful world metadata | Migration treatment |
|---|---|---|
| [Eagle's Nest synopsis](C:/Work/DungeonDraft/Maps/eagles-nest-small-scale/v1/eagles-nest-small-scale.synopsis) | Setting, climate, geography, institutions, six districts and POIs | Retain relevant world-setting material; flag legacy geography/identity and exclude adventure plots |
| [Eagle's Nest analytical wireframe](C:/Work/DungeonDraft/Maps/eagles-nest-small-scale/v1/construction/wireframe.md) | District elevations, architecture, connections and 31 POIs | Preserve location/geographic information with source provenance |
| [Talon's earlier setting](<C:/Work/DungeonDraft/Maps/Vael Outpost/story-setting/setting.md>) | Starting-hub role, services, activities and compound zones | Use Talon Outpost as the current name; legacy filename/title remains a source reference |
| [Talon's earlier synopsis](<C:/Work/DungeonDraft/Maps/Vael Outpost/Vael-Outpost.synopsis>) | Footprint, hub function and map specification | Retain world-setting portions; do not restore obsolete frontier framing |
| [Corrected regional geography](C:/Work/DungeonDraft/Maps/Regional/HYPOTHETICAL_REALM_ROAD_MAP.md) | Terrain, elevation, roads, eastern descent, Harrowed approach and distant western placements | Use for physical relationships only; no adventure dossier or plot import |

Shared background documents also exist under `C:\Work\DungeonDraft\Maps\Lore`: `README.md`, `01_REGIONAL_SETTING_BIBLE.md`, `02_WORLD_FACTIONS.md`, `Alpine_Lore.md`, and `NPCs Eagle's Nest.md`. They contain cosmology, Shroud/Agromancy, alpine, faction and NPC background, but also superseded names, demographic framing and adventure references. **Identify them as mixed historical sources; do not bulk-import their content or treat an older NPC note as overriding a current catalog record.** Any later extraction must be limited to relevant world material and must exclude Vey's adventure data.

No dedicated source folder under `C:\Work\DungeonDraft\Maps\1` is in the migration copy set. Its adventure lore, map dossiers, room goals and rosters are out of scope.

## 5. Structured physical geography and biome metadata

| Original source | Existing app mirror | Contents / structure |
|---|---|---|
| `C:\temp-new-content\world-maps\World_Map_Layout.json` | `../Map-App/geography/layouts/World_Map_Layout.json` | Shared layout: `canvas`, land records with `key,name,coastline,regions,ridges,rivers,hubs,minor_sites`, plus `source,relationships,seavoyages` |
| `C:\temp-new-content\continent-maps\Rejected\The_Vael_Continent_Layout.json` | `../Map-App/geography/layouts/The_Vael_Continent_Layout.json` | `canvas,coastline,regions,ridges,rivers,roads,sites,eastern_district,authority`; named regions, codes and regional anchor transforms |
| `C:\temp-new-content\continent-maps\Rejected\Other_Continents_Layout.json` | `../Map-App/geography/layouts/Other_Continents_Layout.json` | Combined Avarra/Serevain/The Nacre Crown geometry, biome polygons, hubs/sites and descriptive topographic notes |

The paired original/app files were previously copied byte-for-byte and hash-verified. Do not create two independent authoritative datasets merely because both copies exist. The approved migration should select a source copy and record its original lineage.

Geometry uses arrays of `[x,y]` points, polygons and polylines. Region entries have `name` or `kind`, `color` and `points`; hubs/sites often have `name,position`. The Vael's sites are `[code,name,x,y]` tuples. JSON structures are not interchangeable without explicit mapping.

Coordinate systems are **schematic and renderer-specific**, not latitude/longitude or measured travel distances:

- Shared world data uses a 1600×1100 source canvas; its 1800×1200 renderer adds `(100,50)`.
- The Vael uses a 100×80 source grid. Its clean guide maps coordinates with `x_out=200+14*x`, `y_out=100+12*y`; the annotated chart uses different offsets/scales.
- The other three guides fit their coordinate extents uniformly into an 1800×1200 output, centered at `(900,600)`.
- Regional anchor coordinates are a separate frame. Preserve `eastern_district.origin`, `scale`, `bounds` and `regional_anchors` together.

Do not flatten out terrain notes, physical explanations, parent/adjacent relationships or source-authority fields while moving the geometry.

## 6. Location identities, keys, marker coordinates and transforms

Primary marker sources are:

- `C:\temp-new-content\map-keys\Continent_Key_Markers.json`, mirrored at `../Map-App/geography/markers/Continent_Key_Markers.json`.
- `C:\temp-new-content\map-keys\Regional_Reference_Markers.json`, mirrored at `../Map-App/geography/markers/Regional_Reference_Markers.json`.
- `C:\temp-new-content\map-keys\Map_Reference_Keys.md`.
- `C:\temp-new-content\map-keys\continent-key-set-v1\Continent_Location_Key.md`.
- `C:\temp-new-content\map-keys\continent-key-set-v1\continent-locations.csv`.
- `C:\temp-new-content\map-keys\continent-key-set-v1\overlay-verification.json`.
- `C:\temp-new-content\map-keys\Overlay_Preflight.json` — historical state, not a current readiness result.
- `C:\temp-new-content\continent-maps\Rejected\Closer_Continent_Inputs.json`, mirrored under the app's `geography\layouts` — source sizes and crop transforms.
- `C:\temp-new-content\map-keys\overlay-continent-keys.py` — the coordinate transformation and label-placement algorithm, not an authoritative lore register.

The main key data contains **52 records**: The Vael 28; Avarra 8; Serevain 8; The Nacre Crown 8. The separate regional register has 11 tuples. These are different views of the world from the 140 small-place register and 16 airship terminals. Do not assume every marker is a settlement or every named place has a marker.

The key data includes `status`, map `key,name,source,transform_from_previous_preview` and marker `code,name,previous_preview_xy,notes`. Reference coordinates are based on 1600×1073 previews. Regional tuples are `[code,name,x_percent,y_percent,notes]`, measured from the top-left. Crop records use `[left,top,right,bottom]` and source pixel dimensions.

**Key namespaces differ:** the four-land overlay uses A=The Vael, B=Avarra, C=Serevain, D=The Nacre Crown. The world-reference diagram and regional key reuse letter/number codes differently. Preserve a scope/map identifier with each code; bare `A1` is not a universal place ID. Existing H/T/S identifiers also need their own namespaces and cross-references.

The legacy overlay code adds label offsets of `(+32,-24)` after scaling; marker centers can therefore differ from the underlying site point. Preserve the distinction. Its font dependency is `C:\Windows\Fonts\arialbd.ttf`; output circles default to radius 22.

Image-specific coordinates and SHA-256 hashes must remain linked to their original frame even if its artwork is discarded. Record a missing/retired image reference rather than silently attaching old coordinates to a replacement map. Names and world relationships remain useful independently of old pixel positions.

## 7. Map-building inputs, embedded metadata and palette

The map-building information is not confined to JSON. Preserve relevant **text/code** sources even when the paintings they produced are unwanted:

- `C:\temp-new-content\world-wireframes\render-wireframes.ps1` contains embedded scene geometry and annotations in `$atlasScenes` around line 71, including early world arrangement, biomes, named places and airship routes.
- `C:\temp-new-content\world-maps\render-current-world-layout.ps1` consumes the shared layout JSON.
- The two geographic renderers in `C:\temp-new-content\continent-maps\Rejected` consume the detailed and combined layout JSON files. A separate local correction renderer contains local geometric instructions; it is technical image-edit history, not an adventure setting source.
- `generate-other-continent.py` contains substantial geography, architecture and hub prose around lines 17–19; `refine-closer-continent.py` contains additional constraints around lines 16–18; `finish-map-pass.py` and `avarra-v3-and-talon2.py` contain later correction instructions. These are **mixed historical generation sources**, not scripts to run during migration. Exclude any embedded adventure plot from later world-lore extraction.
- Saved `.prompt.txt` files may contain useful geographic requirements and corrections not represented in the geometry. Preserve them as historical text with source/status labels; do not promote every phrase from a failed prompt to accepted lore.

The top level of `C:\temp-new-content\continent-maps\Rejected` contains **81 text/code files**: 42 TXT, 25 JSON, 6 MD, 5 PY and 3 PS1. The JSON set includes 16 input-provenance records, four verification records and five other structured records. The source appendix below lists the text candidates individually. This is **not** a request to save the paintings from that directory.

The adapted renderers are at `../Map-App/geography/renderers`. They read local layouts, use local output directories and refuse overwrites by default. Their source hashes and adaptations are recorded in `../Map-App/config/consolidated_inventory.json`.

Exact existing color/symbol documentation is at **`../Map-App/config/wireframe_palettes.json`**, generated by `../Map-App/scripts/extract_wireframe_palettes.py`. It records five renderer profiles and 50 region-color records. There was no single uniform palette originally; preserve the variants rather than recoloring sources during migration.

Important conventions: pale land fill; blue-gray ocean; gray mountain axes; blue drainage; brown dashed travel routes on The Vael; green forest; teal wetland; tan upland; near-white snow; lavender inhabited cavern margins on Serevain. Small site dots, hub squares or differently sized hub circles vary by renderer. Colors and symbols are diagram semantics, not a final painted-map style specification.

The supplied style crop currently exists at `../Map-App/style_anchor/the-vael-sample.png` and `C:\temp-new-content\continent-maps\Style-Tests-2\the-vael-sample.png`. It is an identified style reference, **not part of this metadata-only copy authorization**. No artwork will be copied without approval covering it.

## 8. Amendment and continuity records

| Source | Treatment |
|---|---|
| `C:\temp-new-content\continent-maps\Rejected\Avarra_Southeast_Revision_v4.md` | Required southeast land/drainage amendment and four descriptive sites; older delta guidance is superseded |
| `C:\temp-new-content\continent-maps\Rejected\The_Vael_Continent_Map_Plan.md` | Geographic corrections, shared location chart and later delivery/correction history; source document, not a new approved-art list |
| `C:\temp-new-content\continent-maps\Rejected\MAP_GENERATION_WORKFLOW.md` | Accumulated method and terrain/playability requirements; apply current directions over older instructions |
| `C:\temp-new-content\continent-maps\Rejected\FINAL_MAP_DELIVERY.md` | Historical delivery and geography/context notes; stale image links must not become artwork-retention requirements |
| `C:\temp-new-content\continent-maps\Rejected\Full_Resolution_Map_Set_v1.md` and matching JSON | Historical image provenance and corrections, not an instruction to preserve those image outputs |
| `C:\temp-new-content\AGENTS.md` and `C:\temp-new-content\continent-maps\Chosen\AGENTS.md` | Owner-rule history; current directions supersede their blanket painting-retention and older scale terminology |

Known issues to preserve explicitly:

1. The shared draft and older Avarra layouts still describe some superseded southeastern water mazes. The amendment governs the required correction; do not blindly reuse old geometry as approved.
2. Old Eagle's Nest/shared lore conflates identities with Vael-Solaar, uses earlier human/frontier framing or direct-gorge descriptions. Retain source provenance while applying later owner corrections.
3. Talon's earlier documents use the name Vael Outpost and frontier language. Talon Outpost is the current world name.
4. Older invented Star-Gouge/Star-Gauge route labels are not approved world locations. They must not be confused with the valid Shrouded Switchbacks.
5. Nacre's rejected extensive farmland instructions and Serevain's misread lavender must not return as biome facts.
6. Historical metadata contains obsolete root paths and old source-image selections. Moving a text file does not repair its embedded references.
7. The old marker preflight says exports were not ready even though later export metadata exists. Preserve both as dated history, not one current state.
8. The earlier setup's clean geographic guides reproduced their stored baselines, but its annotated world chart differed from its historical PNG. This does not require retaining either painting or adopting its labels as stable IDs.
9. The former six-settlement draft is mentioned by the world-plan text, but no separate archive was verified in the scoped source inventory. Do not invent a source path for it.

## 9. Read-only NPC and world references

The Lore Catalog remains outside this migration. Its existing NPC records should be consulted to establish identities, species/lineage, affiliations, home/current locations and relationships before connecting NPCs to atlas places. Existing assignments must not be invented or automatically moved.

The exact verified catalog access points and field names are recorded in the catalog-reference addendum below. Reading is permitted; writing, ingestion, builders, migrations and wholesale copying are not part of this plan. Catalog references to excluded adventure material do not bring that material into scope.

## 10. Proposed organization after approval

No folders below this plan, apart from `docs`, have been created for this migration.

```text
.
  docs\
    migration.md
  sources\
    shared\                 shared world-plan and approved world-background extracts
    the-vael\               regional setting, Eagle's Nest and Talon world metadata
    avarra\                 southeast amendment and relevant source notes
    serevain\               relevant source notes; shared sources stay linked
    the-nacre-crown\        relevant source notes and wilderness corrections
  geography\
    layouts\                shared and named-land geometry
    markers\                scoped codes, positions, crop transforms and keys
    renderers\              local adapted renderer sources, if approved for reuse
  config\                   palette and management configuration snapshots
  history\
    map-metadata\           prompt text, input records, verification and delivery history
    pipeline-setup\         earlier consolidation/setup provenance
    style-research\         optional text-only research archive
  manifests\                approved copy manifest, hashes and source-to-target mapping
```

Use names for primary organization. Where one source contains material for several named lands, preserve its shared nature and link each named-land entry to it; do not manufacture four diverging versions. Retain original identifiers, names, bytes and relative relationships unless a separately approved extraction/normalization is required. An archive may retain a legacy filename for traceability.

The source appendix distinguishes reference-only, mixed-source and copy-candidate material. Its proposed archive buckets are planning labels, not created folders or an instruction to execute a copy now.

## 11. Approval-gated copy procedure

1. Confirm this source list, exclusions and destination organization with the owner. Approval must cover any mixed-source extraction and any optional style-research metadata.
2. Recheck source existence and record original path, destination, byte size and SHA-256 in an approved copy manifest. A missing file is reported; artwork is not regenerated to satisfy a missing historical reference.
3. Copy the approved metadata only. Preserve source bytes where a full-file copy is appropriate. For mixed world/adventure sources, extract only the approved world information into a clearly labeled derivative with original source path and section/line references.
4. Verify destination hashes for byte-identical copies; record derivation details for extracts. Keep original sources unchanged. Deduplicate already identical mirrors by hash without deleting their originals.
5. Resolve paths and key namespaces in new management records without silently modifying approved source copies. Preserve image-specific coordinates as historical until an approved map frame is selected.
6. Validate the migrated location/biome/topography and transport coverage for all four names. Preserve the distinction between proposals, current corrections, canonical external references and history.
7. Make no image requests, compiler calls or catalog writes as part of this metadata migration unless the owner separately authorizes them.

## 12. Exclusions and optional material

**Excluded from the default copy set:** painted maps and previews, keyed artwork/transparent image layers, cached thumbnails, generated trial images, base64-bearing request payloads, raw API image responses, unrelated adventure material, Vey's dedicated adventure files, and the Lore Catalog repository itself.

**Optional text-only research:** `C:\temp-new-content\prompt-term-test` and `C:\temp-new-content\continent-maps\Style-Tests`. Baseline definitions, terms/conditions, CSV matrices and scorecards, observations, analyses, source hashes and user feedback can explain style decisions; they are not world-geography authority. Keep the old experiments paused. Preserve useful text only if approved; do not include their generated image payloads merely because they have a JSON wrapper.

**Reference-only backend guidance:** `C:\Work\DungeonDraft\Maps\WS\scripts\vertex_generate.py`, `C:\Work\DungeonDraft\Asset_Storage\Vael\ANTIGRAVITY-GEMINI-VERTEX-HANDOFF.md`, and `C:\Work\DungeonDraft\Maps\Regional\REGIONAL_MAP_PROMPT_GUIDE.md`. These explain request construction and map-authoring method; they are not new location lore. Legacy style/reference instructions must not override the latest owner-selected style target. No backend script is executed by this plan.

## Catalog-reference addendum

Verified external root: **`C:\Work\Agro_Repos_General\Severed_Valleys_Lore_Catalog`**. Some repository instructions still mention an old `C:\Users\david\...` root; use the verified checkout path. This is a read-only source, not a destination or a planned bulk copy.

| Reference | Exact path |
|---|---|
| NPC records | `C:\Work\Agro_Repos_General\Severed_Valleys_Lore_Catalog\catalog\npcs\*.yaml` |
| Locations and their resident/biome links | `C:\Work\Agro_Repos_General\Severed_Valleys_Lore_Catalog\catalog\locations\*.yaml` |
| Factions | `C:\Work\Agro_Repos_General\Severed_Valleys_Lore_Catalog\catalog\factions\*.yaml` |
| Cross-entity relationships | `C:\Work\Agro_Repos_General\Severed_Valleys_Lore_Catalog\catalog\relationships\*.yaml` |
| General routing index | `C:\Work\Agro_Repos_General\Severed_Valleys_Lore_Catalog\indexes\canon-index.yaml` |
| Location/ancestry routing index | `C:\Work\Agro_Repos_General\Severed_Valleys_Lore_Catalog\indexes\location-index.yaml` |
| Shared and NPC schemas | `C:\Work\Agro_Repos_General\Severed_Valleys_Lore_Catalog\schemas\common.schema.json`; `C:\Work\Agro_Repos_General\Severed_Valleys_Lore_Catalog\schemas\npc.schema.json` |
| Location, faction and relationship schemas | `C:\Work\Agro_Repos_General\Severed_Valleys_Lore_Catalog\schemas\location.schema.json`; `C:\Work\Agro_Repos_General\Severed_Valleys_Lore_Catalog\schemas\faction.schema.json`; `C:\Work\Agro_Repos_General\Severed_Valleys_Lore_Catalog\schemas\relationship.schema.json` |
| Controlled vocabulary | `C:\Work\Agro_Repos_General\Severed_Valleys_Lore_Catalog\schemas\taxonomy.yaml` |
| Identity/reference rules | `C:\Work\Agro_Repos_General\Severed_Valleys_Lore_Catalog\docs\architecture\IDS_AND_FILENAMES.md` |
| Discovery protocol | `C:\Work\Agro_Repos_General\Severed_Valleys_Lore_Catalog\docs\architecture\CANON_DISCOVERY_PROTOCOL.md` |
| Open continuity issues | `C:\Work\Agro_Repos_General\Severed_Valleys_Lore_Catalog\docs\logs\continuity-conflicts` |
| Repository metadata and instructions | `C:\Work\Agro_Repos_General\Severed_Valleys_Lore_Catalog\CATALOG_METADATA.md`; `C:\Work\Agro_Repos_General\Severed_Valleys_Lore_Catalog\AGENTS.md` |

At this audit the record directories contain **195 NPC YAML files, 41 location files, 11 faction files and 34 relationship files**. These are file counts across editorial statuses, not a claim that every record is approved canon. README counts are stale and should not be used as current totals. No full roster-assignment audit was performed.

NPC records expose stable `id`, `title`, `aliases`, `status`, `visibility`, `summary`, `location_ids`, `area_ids`, `canon_dependencies`, `related_ids`, `source_manuscripts`, `asset_ids`, `conflict_ids`, `source_references` and `provenance`. Relevant nested fields include:

```text
identity:
  pronouns, ancestry_or_species, species_id, occupation,
  narrative_roles, distinguishing_features
continuity:
  current_status, home_location_id, current_location_id,
  faction_ids, relationship_ids, event_ids, chronology_notes
knowledge:
  public_facts, gm_only_facts, secrets
presentation:
  personality, motivations, voice_notes, appearance
```

Location geography includes `parent_location_id`, `child_location_ids`, `contained_location_ids`, `connected_location_ids`, `biomes`, `access_notes` and `spatial_notes`; biome entries use `{name,role,notes}`. Location population includes `resident_ids`, `creature_ids` and `faction_ids`. Relationship records expose `relationship_type`, `subject_ids`, `object_ids`, `epistemic_status` and `details`.

Use stable IDs and explicit statuses (`canon`, `draft`, `disputed`, `deprecated`), not filename guesses or index membership. Filenames/display names can diverge: the checked `ada-rell.yaml` retains ID `npc.severed-valleys.ada-rell` while its current title is Nymara Vaelith and Ada Rell is an alias. Preserve missing/unassigned location links rather than inventing a placement. Respect public versus GM-only information when making player-facing maps.

Existing search views are `tools\catalog-search\index.html`, `dist\index.html` and `dist\catalog-data.js` under the external root. They are discovery aids or snapshots; YAML records remain the source. Do not run search/index builders, validators or deployment commands for this documentation task. The retained `manuscripts\` source references do not imply that directory exists in this checkout; it was absent during the bounded audit.

No catalog files have been changed or copied. Any later catalog snapshot/export needs an explicitly approved scope and provenance; it is not included in the proposed metadata copy set.

## Source appendix

The following finite inventories document the existing text/structured sources. Rows identify sources; they do not authorize wholesale content ingestion. No artwork is listed for copying. Full-file candidates and mixed sources require the approval and filtering rules above.

### A. Shared narrative and world-setting sources

Treatment: Primary source candidates; world-only extraction where a source also contains an excluded adventure plot. No dedicated Vey adventure source is included.

Proposed bucket after approval: sources/shared and sources/the-vael, with location-specific subfolders

| Exact source path | Bytes | SHA-256 at discovery |
|---|---:|---|
| [C:\temp-new-content\Severed_Valleys_World_Plan_Draft.md](<C:/temp-new-content/Severed_Valleys_World_Plan_Draft.md>) | 93601 | 9e7c9c51043c681343615ac28e121814341fa18d1085a97bf91b64e0e616aa89 |
| [C:\Work\DungeonDraft\Maps\eagles-nest-small-scale\v1\construction\wireframe.md](<C:/Work/DungeonDraft/Maps/eagles-nest-small-scale/v1/construction/wireframe.md>) | 17537 | 43b287f4ae870d01d230744d6f2f85ac3c2abb1799bdb0cf2c6bf0cf6016718b |
| [C:\Work\DungeonDraft\Maps\eagles-nest-small-scale\v1\eagles-nest-small-scale.synopsis](<C:/Work/DungeonDraft/Maps/eagles-nest-small-scale/v1/eagles-nest-small-scale.synopsis>) | 37174 | 53855ab298dd1763798b3064a21def22bc5d7fa6e6d4d4b1b099f50fbc0f9c7b |
| [C:\Work\DungeonDraft\Maps\Regional\HYPOTHETICAL_REALM_ROAD_MAP.md](<C:/Work/DungeonDraft/Maps/Regional/HYPOTHETICAL_REALM_ROAD_MAP.md>) | 24064 | 3e98c45cd16e76074c6f5d8e7e61be1e346d262bcd48b9dfd6b87676113092f7 |
| [C:\Work\DungeonDraft\Maps\Vael Outpost\story-setting\setting.md](<C:/Work/DungeonDraft/Maps/Vael Outpost/story-setting/setting.md>) | 4624 | 960afe106762970a0d66ad65e4480a5db10ce70a2af963f0ed89d05ac7367d51 |
| [C:\Work\DungeonDraft\Maps\Vael Outpost\Vael-Outpost.synopsis](<C:/Work/DungeonDraft/Maps/Vael Outpost/Vael-Outpost.synopsis>) | 8742 | b06048fc28d87a9760341181ed7fbeb9e52249fff80a22c387a02a529604c37a |

### B. Mixed historical world background

Treatment: Reference-only until relevant world passages are approved for extraction. Do not bulk-import old identities, factions or adventure plots; catalog NPC identities remain external read-only references.

Proposed bucket after approval: sources/shared/background-extracts, only for approved world passages

| Exact source path | Bytes | SHA-256 at discovery |
|---|---:|---|
| [C:\Work\DungeonDraft\Maps\Lore\01_REGIONAL_SETTING_BIBLE.md](<C:/Work/DungeonDraft/Maps/Lore/01_REGIONAL_SETTING_BIBLE.md>) | 4991 | e594783287875224d7ac90c2a254fe4cc165e087f28398b4fa65cbf01cdad808 |
| [C:\Work\DungeonDraft\Maps\Lore\02_WORLD_FACTIONS.md](<C:/Work/DungeonDraft/Maps/Lore/02_WORLD_FACTIONS.md>) | 3753 | 7b6ef4140cf69a16ad0cbffc0febeccb16b47b9602ab3c57b6ab2cfa8df9ddda |
| [C:\Work\DungeonDraft\Maps\Lore\Alpine_Lore.md](<C:/Work/DungeonDraft/Maps/Lore/Alpine_Lore.md>) | 8588 | b2253b6f925ac937d362c8e3b194141566548b0e16804cb752e273c8f89a7976 |
| [C:\Work\DungeonDraft\Maps\Lore\NPCs Eagle's Nest.md](<C:/Work/DungeonDraft/Maps/Lore/NPCs Eagle's Nest.md>) | 11359 | d60eacc0f98b73aee1b10a56a954733721f202fe4bd2c236b1f72057f2364269 |
| [C:\Work\DungeonDraft\Maps\Lore\README.md](<C:/Work/DungeonDraft/Maps/Lore/README.md>) | 2254 | ee0af98e3131f41dcee203f957b6bf07d8cca847d2156809e8ac46bb9e5fc97f |

### C. Shared layout, location keys, transforms and source tools

Treatment: Preserve semantic data and management algorithms. Source instructions and preflight/export records require status labels; geometry and image-key coordinates have different frames.

Proposed bucket after approval: geography/layouts, geography/markers, geography/renderers and history/map-metadata, according to role

| Exact source path | Bytes | SHA-256 at discovery |
|---|---:|---|
| [C:\temp-new-content\AGENTS.md](<C:/temp-new-content/AGENTS.md>) | 2207 | 0f8b5f66454d2cd4c338eb663149823e4d8f9f41678bbfc3198b6e02d606acce |
| [C:\temp-new-content\map-keys\Continent_Key_Markers.json](<C:/temp-new-content/map-keys/Continent_Key_Markers.json>) | 11811 | 51d5238704c33d8c2d1827787aed3b72cb383420e084dc04d576a62e92a5e485 |
| [C:\temp-new-content\map-keys\continent-key-set-v1\Continent_Location_Key.md](<C:/temp-new-content/map-keys/continent-key-set-v1/Continent_Location_Key.md>) | 3977 | 9f06461767021f24c9889a73b11269be1b0d7c21514e0bce30da5b3b0b96369e |
| [C:\temp-new-content\map-keys\continent-key-set-v1\continent-locations.csv](<C:/temp-new-content/map-keys/continent-key-set-v1/continent-locations.csv>) | 2911 | 38344d2e9ac626dbbf1c781811b0f37216146aa83c8360ead10cffa624309227 |
| [C:\temp-new-content\map-keys\continent-key-set-v1\overlay-verification.json](<C:/temp-new-content/map-keys/continent-key-set-v1/overlay-verification.json>) | 5470 | 077abceefe8f4b5d5c2e64169561b1e1b37a7ed4d72e199b5e10896c808449ef |
| [C:\temp-new-content\map-keys\Map_Reference_Keys.md](<C:/temp-new-content/map-keys/Map_Reference_Keys.md>) | 2491 | 768ff654a4eb3e1f85bdb372411cd682ee65188db22df25d1a8319edcfedf8ad |
| [C:\temp-new-content\map-keys\Overlay_Preflight.json](<C:/temp-new-content/map-keys/Overlay_Preflight.json>) | 683 | 7178be961b68ce2c81f94738f82f29ce428247d42f4345612368b2da6386af58 |
| [C:\temp-new-content\map-keys\overlay-continent-keys.py](<C:/temp-new-content/map-keys/overlay-continent-keys.py>) | 6232 | 2816b603176141f44c68df91b5cafb1d8b9f6e7370f3d0a04bb7d6785313cd10 |
| [C:\temp-new-content\map-keys\Regional_Reference_Markers.json](<C:/temp-new-content/map-keys/Regional_Reference_Markers.json>) | 1425 | dbf7cd9b69a970711bf5ee4368cd7e620bbe361f1045dda56d274b57874a6f2b |
| [C:\temp-new-content\world-maps\render-current-world-layout.ps1](<C:/temp-new-content/world-maps/render-current-world-layout.ps1>) | 3340 | 8c1e969b26104d3d78726e4ed43d31ac5d64692f41b8b71e307589cdfe3c90e9 |
| [C:\temp-new-content\world-maps\severed-valleys-world-map-v1-prompt.txt](<C:/temp-new-content/world-maps/severed-valleys-world-map-v1-prompt.txt>) | 6420 | 33a76aeb87669a35b6475887dafcf8171fa25fa57dc4aa8077b67bf4f46e635a |
| [C:\temp-new-content\world-maps\World_Map_Layout.json](<C:/temp-new-content/world-maps/World_Map_Layout.json>) | 26839 | d1a9c75eeeedb2da5e58c851b778aa1a397858140bc5223d282852b587bfa309 |
| [C:\temp-new-content\world-maps\world-current-painted-v1.prompt.txt](<C:/temp-new-content/world-maps/world-current-painted-v1.prompt.txt>) | 3805 | fc0e8e39b3d90d1aae7b07994be68469ec7234163a3a1b3f60d997b868826713 |
| [C:\temp-new-content\world-wireframes\render-wireframes.ps1](<C:/temp-new-content/world-wireframes/render-wireframes.ps1>) | 24606 | 6fb1d9fa683bf414955a44390912c8709a0a92cabdb46ebb5032c49d9731f2e3 |

### D. Named-land geometry, amendments and map-management history

Treatment: 81 text/code sources, not an artwork copy list. Promote required world corrections separately from superseded prompts. Local edit geometry is technical history only; embedded adventure content must not be imported as world lore. Do not execute historical generation code.

Proposed bucket after approval: geography/layouts; sources/the-vael; sources/avarra; history/map-metadata grouped by the four names

| Exact source path | Bytes | SHA-256 at discovery |
|---|---:|---|
| [C:\temp-new-content\continent-maps\Rejected\Avarra_Southeast_Revision_v4.md](<C:/temp-new-content/continent-maps/Rejected/Avarra_Southeast_Revision_v4.md>) | 3429 | 87f3ce565f5ea8fbefbfb620565ba8e5f541047b317309f5dc8c4d4ed2f0fed1 |
| [C:\temp-new-content\continent-maps\Rejected\avarra-4k-v1-clean.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/avarra-4k-v1-clean.prompt.txt>) | 1505 | 0794704a887c2516843055be7b39c878bc6c32128872cda8fd7fe497ab13c388 |
| [C:\temp-new-content\continent-maps\Rejected\avarra-4k-v1.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/avarra-4k-v1.prompt.txt>) | 5187 | 995abb4293fc823f147bfa79300778da3e7c524a06efaf1b6cfd72962ecdedaa |
| [C:\temp-new-content\continent-maps\Rejected\avarra-closer-v1.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/avarra-closer-v1.prompt.txt>) | 2699 | 4d2fd09c5ab81f004f3a838b6bb4ba05ff655501cb38153403922383c70f426a |
| [C:\temp-new-content\continent-maps\Rejected\avarra-closer-v2-final.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/avarra-closer-v2-final.prompt.txt>) | 968 | 1f62fec4df279dfe0bf045b34cdaae1a18eb85e7b8fbb63480499f03a8b1a319 |
| [C:\temp-new-content\continent-maps\Rejected\avarra-closer-v2-improved.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/avarra-closer-v2-improved.prompt.txt>) | 97 | de61960cc56a50cee15577b34b6566a2b0c0b363831b09d5ac0e104ccf152e0f |
| [C:\temp-new-content\continent-maps\Rejected\avarra-closer-v2-scaled.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/avarra-closer-v2-scaled.prompt.txt>) | 2194 | a5bd113441bc4b5941df50b490451562cdbf7925a8a7191400b86702c6bcd7f5 |
| [C:\temp-new-content\continent-maps\Rejected\avarra-from-scratch-v3-final.inputs.json](<C:/temp-new-content/continent-maps/Rejected/avarra-from-scratch-v3-final.inputs.json>) | 472 | 75a3b5a308a3eed5d5d236e978f0e2cd6e61cb0f49968227a7bd6612f4d905a5 |
| [C:\temp-new-content\continent-maps\Rejected\avarra-from-scratch-v3-final.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/avarra-from-scratch-v3-final.prompt.txt>) | 916 | 0f14478fd78db22dc914a276a5e15c97c0b872dbf522412e28a3e86a9ecbbe64 |
| [C:\temp-new-content\continent-maps\Rejected\avarra-from-scratch-v3-improved.inputs.json](<C:/temp-new-content/continent-maps/Rejected/avarra-from-scratch-v3-improved.inputs.json>) | 442 | 7f4627f33a362d199dc2e1374bd63d08a4e11c97ba210bbf5ee21f53c69c692f |
| [C:\temp-new-content\continent-maps\Rejected\avarra-from-scratch-v3-improved.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/avarra-from-scratch-v3-improved.prompt.txt>) | 97 | de61960cc56a50cee15577b34b6566a2b0c0b363831b09d5ac0e104ccf152e0f |
| [C:\temp-new-content\continent-maps\Rejected\avarra-from-scratch-v3.inputs.json](<C:/temp-new-content/continent-maps/Rejected/avarra-from-scratch-v3.inputs.json>) | 954 | eab00790d6428e3113281fefa6920aeb27c6c9dfc2f34dfee58bad55a3921c5e |
| [C:\temp-new-content\continent-maps\Rejected\avarra-from-scratch-v3.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/avarra-from-scratch-v3.prompt.txt>) | 3806 | 6cdf368697c07ba6cd1e5aa8c9303c03fd558087f11e934a01bacca10eb6a039 |
| [C:\temp-new-content\continent-maps\Rejected\avarra-full-resolution-v1-clean.inputs.json](<C:/temp-new-content/continent-maps/Rejected/avarra-full-resolution-v1-clean.inputs.json>) | 468 | 1ada894208a5757720a5f9d8f32f98dfe3cc09d6a5cee8a88dfbd8f01c11e9ef |
| [C:\temp-new-content\continent-maps\Rejected\avarra-full-resolution-v1-clean.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/avarra-full-resolution-v1-clean.prompt.txt>) | 1142 | 2e7a5cbcf34492c3b595514dd33ea381cac54e40f2143bfb673e8e2ee6c9f0e9 |
| [C:\temp-new-content\continent-maps\Rejected\avarra-full-resolution-v1.inputs.json](<C:/temp-new-content/continent-maps/Rejected/avarra-full-resolution-v1.inputs.json>) | 1059 | 30e51f7936e96c1d8810d7e7106f210b1570c0b9f33a3cf5ccc0f024b78512d7 |
| [C:\temp-new-content\continent-maps\Rejected\avarra-full-resolution-v1.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/avarra-full-resolution-v1.prompt.txt>) | 97 | de61960cc56a50cee15577b34b6566a2b0c0b363831b09d5ac0e104ccf152e0f |
| [C:\temp-new-content\continent-maps\Rejected\avarra-southeast-hills-v4-final.inputs.json](<C:/temp-new-content/continent-maps/Rejected/avarra-southeast-hills-v4-final.inputs.json>) | 476 | 46a1b7cddb98a29e4b262f3bf006332e91d4ce2855c2950e918febee915b2a7b |
| [C:\temp-new-content\continent-maps\Rejected\avarra-southeast-hills-v4-final.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/avarra-southeast-hills-v4-final.prompt.txt>) | 2073 | acd0c59982859efbb3744efe73d4d40049921b23f13ec0aebe5001e5cae2396b |
| [C:\temp-new-content\continent-maps\Rejected\avarra-southeast-hills-v4-improved.inputs.json](<C:/temp-new-content/continent-maps/Rejected/avarra-southeast-hills-v4-improved.inputs.json>) | 665 | ed54a0c111f182568905da42f3af086d4519f02768dc9ec1ac398fef20bcf1c8 |
| [C:\temp-new-content\continent-maps\Rejected\avarra-southeast-hills-v4-improved.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/avarra-southeast-hills-v4-improved.prompt.txt>) | 97 | de61960cc56a50cee15577b34b6566a2b0c0b363831b09d5ac0e104ccf152e0f |
| [C:\temp-new-content\continent-maps\Rejected\avarra-southeast-hills-v4-refined.inputs.json](<C:/temp-new-content/continent-maps/Rejected/avarra-southeast-hills-v4-refined.inputs.json>) | 485 | 90e7a02f550a191d075e5592fe04963590fe65c78ea8de54f3b7e6fbfa66767b |
| [C:\temp-new-content\continent-maps\Rejected\avarra-southeast-hills-v4-refined.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/avarra-southeast-hills-v4-refined.prompt.txt>) | 2371 | f16f1a3c81788199ce58a78b27c25f305effbe11a742ce761c629adce434747e |
| [C:\temp-new-content\continent-maps\Rejected\avarra-southeast-hills-v4-verification.json](<C:/temp-new-content/continent-maps/Rejected/avarra-southeast-hills-v4-verification.json>) | 746 | 55941aea0d50a6777c6675b8a0449d3dd6e545314233ed110976eb3dc5f96f03 |
| [C:\temp-new-content\continent-maps\Rejected\avarra-southeast-hills-v4.inputs.json](<C:/temp-new-content/continent-maps/Rejected/avarra-southeast-hills-v4.inputs.json>) | 494 | 63805763b5d28e8a37f78853657155232bf568d4a0d27b34375e00189ab2c0fd |
| [C:\temp-new-content\continent-maps\Rejected\avarra-southeast-hills-v4.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/avarra-southeast-hills-v4.prompt.txt>) | 3634 | 520de0a38be63d2dc30304ae27af5420c64336851a42afa80770a4f45fb180cc |
| [C:\temp-new-content\continent-maps\Rejected\avarra-v3-and-talon2-verification.json](<C:/temp-new-content/continent-maps/Rejected/avarra-v3-and-talon2-verification.json>) | 539 | 94b728926e013aba1d387bf75986cc970a3e8f2362c0df0211ef018ec55533a9 |
| [C:\temp-new-content\continent-maps\Rejected\avarra-v3-and-talon2.py](<C:/temp-new-content/continent-maps/Rejected/avarra-v3-and-talon2.py>) | 30995 | 81b3c3c39f5cd92fe82963bcce8448471356cf57c715ec787bec8032563de1d0 |
| [C:\temp-new-content\continent-maps\Rejected\Closer_Continent_Inputs.json](<C:/temp-new-content/continent-maps/Rejected/Closer_Continent_Inputs.json>) | 1021 | 1f083581d576b769f4329a34bff9292e876e34cc812c78c41d47ec0ebee1d100 |
| [C:\temp-new-content\continent-maps\Rejected\draw-talon-try-1-wireframe.ps1](<C:/temp-new-content/continent-maps/Rejected/draw-talon-try-1-wireframe.ps1>) | 2851 | 491ae0d10f22b7919c18e49501513decc724935430160c93e697319947ba4d95 |
| [C:\temp-new-content\continent-maps\Rejected\FINAL_MAP_DELIVERY.md](<C:/temp-new-content/continent-maps/Rejected/FINAL_MAP_DELIVERY.md>) | 10802 | 625bef0378fffad82594cef0152d57564efdd81a4933ec7e23c97d4f428dcfa0 |
| [C:\temp-new-content\continent-maps\Rejected\finish-map-pass.py](<C:/temp-new-content/continent-maps/Rejected/finish-map-pass.py>) | 11899 | df62e60267f7af41ea636735e57ec7e25e1fa80bd95400605a8c21b404360e55 |
| [C:\temp-new-content\continent-maps\Rejected\Full_Resolution_Map_Set_v1.json](<C:/temp-new-content/continent-maps/Rejected/Full_Resolution_Map_Set_v1.json>) | 1640 | 733bcba2d4ef9895449fb3227fd49aba602981b10ccf4e557086e6eed321ccbd |
| [C:\temp-new-content\continent-maps\Rejected\Full_Resolution_Map_Set_v1.md](<C:/temp-new-content/continent-maps/Rejected/Full_Resolution_Map_Set_v1.md>) | 3275 | 3dd7fcaa97778789e9d1254de65ba2e1011117f1d4df5a472a13f01d9433b1c6 |
| [C:\temp-new-content\continent-maps\Rejected\generate-other-continent.py](<C:/temp-new-content/continent-maps/Rejected/generate-other-continent.py>) | 10398 | ea47bfe68579c3cf5588bc5a03340b51fdec07d7c361cc4b6d0e8695af760b9c |
| [C:\temp-new-content\continent-maps\Rejected\MAP_GENERATION_WORKFLOW.md](<C:/temp-new-content/continent-maps/Rejected/MAP_GENERATION_WORKFLOW.md>) | 8582 | 0645763ef521152b7755f28b42fb44a00570835b376564d785a7ad1c56360715 |
| [C:\temp-new-content\continent-maps\Rejected\nacre-crown-4k-v1.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/nacre-crown-4k-v1.prompt.txt>) | 5305 | 250cb1237835afc207e64e8b91105e5d26c04fceffe18b0b0b7f3ae82f90d030 |
| [C:\temp-new-content\continent-maps\Rejected\nacre-crown-closer-v1.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/nacre-crown-closer-v1.prompt.txt>) | 2752 | 7881b5bbf05f585b6934cc114f2d107fa417dba67b0a0b25a5dc184bcf60dc71 |
| [C:\temp-new-content\continent-maps\Rejected\nacre-crown-closer-v2-final.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/nacre-crown-closer-v2-final.prompt.txt>) | 968 | 1f62fec4df279dfe0bf045b34cdaae1a18eb85e7b8fbb63480499f03a8b1a319 |
| [C:\temp-new-content\continent-maps\Rejected\nacre-crown-closer-v2-improved.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/nacre-crown-closer-v2-improved.prompt.txt>) | 97 | de61960cc56a50cee15577b34b6566a2b0c0b363831b09d5ac0e104ccf152e0f |
| [C:\temp-new-content\continent-maps\Rejected\nacre-crown-closer-v2-scaled-corrected.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/nacre-crown-closer-v2-scaled-corrected.prompt.txt>) | 839 | 8200a2339a8cedcd418e26a398e9b894a6379bd98e8184906cb93458e9533893 |
| [C:\temp-new-content\continent-maps\Rejected\nacre-crown-closer-v2-scaled.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/nacre-crown-closer-v2-scaled.prompt.txt>) | 2220 | 85efb8b9303b3c1ee1488011407f6bc0913e4a1dd23e377370fc352ebfc0b160 |
| [C:\temp-new-content\continent-maps\Rejected\nacre-crown-light-illustrated-v1.inputs.json](<C:/temp-new-content/continent-maps/Rejected/nacre-crown-light-illustrated-v1.inputs.json>) | 987 | 2288ffdba697e39fd25ccaebb5cf2a4c6a9a4fae3391887142ac74b44f621854 |
| [C:\temp-new-content\continent-maps\Rejected\nacre-crown-light-illustrated-v1.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/nacre-crown-light-illustrated-v1.prompt.txt>) | 2407 | b6c7f5f7a0fe98a2f88e3032121d38c467479c5ff2c8629bbdb0e8a88fe88387 |
| [C:\temp-new-content\continent-maps\Rejected\nacre-crown-light-illustrated-v1.verification.json](<C:/temp-new-content/continent-maps/Rejected/nacre-crown-light-illustrated-v1.verification.json>) | 356 | 59cc6167e576cdcc0c53c9b13ecd7f078c640990d4e14d425e0b478891c7ccab |
| [C:\temp-new-content\continent-maps\Rejected\nacre-crown-wild-color-v3-improved.inputs.json](<C:/temp-new-content/continent-maps/Rejected/nacre-crown-wild-color-v3-improved.inputs.json>) | 526 | 0129fe41a82488db07f45fb8a5dcd9446dfbe3dbc1f232b92085b108f08854b7 |
| [C:\temp-new-content\continent-maps\Rejected\nacre-crown-wild-color-v3-improved.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/nacre-crown-wild-color-v3-improved.prompt.txt>) | 97 | de61960cc56a50cee15577b34b6566a2b0c0b363831b09d5ac0e104ccf152e0f |
| [C:\temp-new-content\continent-maps\Rejected\nacre-crown-wild-color-v3.inputs.json](<C:/temp-new-content/continent-maps/Rejected/nacre-crown-wild-color-v3.inputs.json>) | 904 | 212ed53726a1b9bd936c065e512b1a4fcae13da48b4e64ad8020157cc61e4434 |
| [C:\temp-new-content\continent-maps\Rejected\nacre-crown-wild-color-v3.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/nacre-crown-wild-color-v3.prompt.txt>) | 2655 | 211d7f6b0d3f27d73aa8a89875b102c41c1c8190372e4ad5d5feb38ecfe1f6a5 |
| [C:\temp-new-content\continent-maps\Rejected\nacre-crown-wild-v3-verification.json](<C:/temp-new-content/continent-maps/Rejected/nacre-crown-wild-v3-verification.json>) | 368 | 1ddb39d2c3c8a9aa25ac989dd53dcbf1e1f788e72b0bc8f58fd65f118c45001e |
| [C:\temp-new-content\continent-maps\Rejected\Other_Continents_Layout.json](<C:/temp-new-content/continent-maps/Rejected/Other_Continents_Layout.json>) | 18362 | d6c99b8c74dfd8a20064322a9d54c95f68a09129063fccb774ced63a48ce05a6 |
| [C:\temp-new-content\continent-maps\Rejected\refine-closer-continent.py](<C:/temp-new-content/continent-maps/Rejected/refine-closer-continent.py>) | 5392 | 064d65d5c7ddc32172ea2d509655050f09819e1ed467f93e6494b2d1ee530ea4 |
| [C:\temp-new-content\continent-maps\Rejected\render-continent-layout.ps1](<C:/temp-new-content/continent-maps/Rejected/render-continent-layout.ps1>) | 5541 | d96a2948da77c409b8eb05570ac3a716352a587666e6a570e771914cc3a62387 |
| [C:\temp-new-content\continent-maps\Rejected\render-other-continent-guides.ps1](<C:/temp-new-content/continent-maps/Rejected/render-other-continent-guides.ps1>) | 2490 | d874c5317191340cb815fbb7e822dbd0b824aa8e3bef974d20df4334ebd71454 |
| [C:\temp-new-content\continent-maps\Rejected\run-talon-two-tests.py](<C:/temp-new-content/continent-maps/Rejected/run-talon-two-tests.py>) | 4714 | 08acc7eb7374d4f15f32e914d2f44b0b1db7a96f9f741f34036d7a03031898c1 |
| [C:\temp-new-content\continent-maps\Rejected\serevain-4k-v1.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/serevain-4k-v1.prompt.txt>) | 5256 | eb81bab9cae899da9b0e9bbb7cab502f2f6efa1e4293fa0f1ffb980c32720a4a |
| [C:\temp-new-content\continent-maps\Rejected\serevain-closer-v1.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/serevain-closer-v1.prompt.txt>) | 2749 | 611ad2ae1dad9204765d4bcaee01e9b1768b75d38f43870a3657341c56fd7f3d |
| [C:\temp-new-content\continent-maps\Rejected\serevain-closer-v2-final.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/serevain-closer-v2-final.prompt.txt>) | 968 | 1f62fec4df279dfe0bf045b34cdaae1a18eb85e7b8fbb63480499f03a8b1a319 |
| [C:\temp-new-content\continent-maps\Rejected\serevain-closer-v2-improved.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/serevain-closer-v2-improved.prompt.txt>) | 97 | de61960cc56a50cee15577b34b6566a2b0c0b363831b09d5ac0e104ccf152e0f |
| [C:\temp-new-content\continent-maps\Rejected\serevain-closer-v2-scaled-corrected.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/serevain-closer-v2-scaled-corrected.prompt.txt>) | 839 | 8200a2339a8cedcd418e26a398e9b894a6379bd98e8184906cb93458e9533893 |
| [C:\temp-new-content\continent-maps\Rejected\serevain-closer-v2-scaled.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/serevain-closer-v2-scaled.prompt.txt>) | 2217 | 4a7b9bd744b35a1452c4a9c7c3f5dc16b23d7334da6eae3f8d0cba23c3299043 |
| [C:\temp-new-content\continent-maps\Rejected\serevain-closer-v2-terrain.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/serevain-closer-v2-terrain.prompt.txt>) | 800 | 677ddead08d7e2de4aa8f3719f04b5b2d9bd9d9aaacbda414e9cc509bf2c0af9 |
| [C:\temp-new-content\continent-maps\Rejected\serevain-full-resolution-v1-clean.inputs.json](<C:/temp-new-content/continent-maps/Rejected/serevain-full-resolution-v1-clean.inputs.json>) | 469 | 29b5d44fd24910054212b6b82c3a5c2211d0b5a6fc4ffe7ac13abe7398d18a1c |
| [C:\temp-new-content\continent-maps\Rejected\serevain-full-resolution-v1.inputs.json](<C:/temp-new-content/continent-maps/Rejected/serevain-full-resolution-v1.inputs.json>) | 1042 | 5bd90bad705a77d9cbdcaaa0014f792d3d1c7efc30e115d84470e2adfe4a7c1c |
| [C:\temp-new-content\continent-maps\Rejected\serevain-full-resolution-v1.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/serevain-full-resolution-v1.prompt.txt>) | 97 | de61960cc56a50cee15577b34b6566a2b0c0b363831b09d5ac0e104ccf152e0f |
| [C:\temp-new-content\continent-maps\Rejected\talon-try-1-geometry.json](<C:/temp-new-content/continent-maps/Rejected/talon-try-1-geometry.json>) | 100 | 36efc59f7124d83421d8890b328dadf10a1937e49ad09ae8c98247466fed0eb8 |
| [C:\temp-new-content\continent-maps\Rejected\talon-try-1-no-border.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/talon-try-1-no-border.prompt.txt>) | 681 | 85ea53040475b8b08b9bed2cc13aedd8e452d5d770ba49f9884837d625531cd8 |
| [C:\temp-new-content\continent-maps\Rejected\talon-try-1-wireframe.md](<C:/temp-new-content/continent-maps/Rejected/talon-try-1-wireframe.md>) | 3562 | c6356b6fec60ab977d57d405a6480e154416977ecc5d76f4f7bd477160e981c6 |
| [C:\temp-new-content\continent-maps\Rejected\talon-try-1.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/talon-try-1.prompt.txt>) | 2186 | f9895a8d0e1b0e2c0c2017464591883c0c9e942f3ef86a4ebd94960f66585117 |
| [C:\temp-new-content\continent-maps\Rejected\talon-try-2-no-frame-no-star-v1.inputs.json](<C:/temp-new-content/continent-maps/Rejected/talon-try-2-no-frame-no-star-v1.inputs.json>) | 392 | 2bde2d159af53c38e61a1579787ccd0a1415f84b6ef57260a5c91fa2adc7e78c |
| [C:\temp-new-content\continent-maps\Rejected\talon-try-2-no-frame-no-star-v1.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/talon-try-2-no-frame-no-star-v1.prompt.txt>) | 1309 | b867b9f462d600b1a0743b57ea3e2e2d382540ef7b59993a5af518c17162916d |
| [C:\temp-new-content\continent-maps\Rejected\talon-try-2.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/talon-try-2.prompt.txt>) | 473 | 5cbc4d63695247328044651ed6555126f29f32751579b3538a60d337403948ca |
| [C:\temp-new-content\continent-maps\Rejected\The_Vael_Continent_Layout.json](<C:/temp-new-content/continent-maps/Rejected/The_Vael_Continent_Layout.json>) | 14535 | 555c2e5e52d7979c2432dc7d7072379347df63755c02913c43b612a8813a4304 |
| [C:\temp-new-content\continent-maps\Rejected\The_Vael_Continent_Map_Plan.md](<C:/temp-new-content/continent-maps/Rejected/The_Vael_Continent_Map_Plan.md>) | 14475 | 1d0bcfd392c380d4b24f494581cb0d9da6a5021ff4805d5499fc1360963fc459 |
| [C:\temp-new-content\continent-maps\Rejected\the-vael-clean-master-v1.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/the-vael-clean-master-v1.prompt.txt>) | 815 | dd7785a848fbbadd1a2c18f06468d992f4ec337794e240c9977225addc91b50b |
| [C:\temp-new-content\continent-maps\Rejected\the-vael-clean-master-v2.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/the-vael-clean-master-v2.prompt.txt>) | 549 | 5457582c69d04f271a2be9e680d05a7e16760d175694088baef41daab78b1cc1 |
| [C:\temp-new-content\continent-maps\Rejected\the-vael-continent-landscape-v3-improved-test-text-free.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/the-vael-continent-landscape-v3-improved-test-text-free.prompt.txt>) | 68 | 327077f69a74e84448e7cd91882e7303fcc5df0c0ede2c1e3ded928c68334940 |
| [C:\temp-new-content\continent-maps\Rejected\the-vael-continent-landscape-v3-improved-test.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/the-vael-continent-landscape-v3-improved-test.prompt.txt>) | 38 | 7ce4778dc2d3839b09d090fc95c299523448cf0da3acea9cff819bb7410df855 |
| [C:\temp-new-content\continent-maps\Rejected\the-vael-continent-landscape-v3.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/the-vael-continent-landscape-v3.prompt.txt>) | 5812 | 29dad187f7bf3aba0bf9efbd470fbb90705431d8ea9d21ac3d8ac6a7ffe49720 |
| [C:\temp-new-content\continent-maps\Rejected\the-vael-continent-talon-correction-v1.prompt.txt](<C:/temp-new-content/continent-maps/Rejected/the-vael-continent-talon-correction-v1.prompt.txt>) | 2344 | 6ceb6262f879ac84b730188a363147b3640dfcbdd7b76cca2b8c5f85f23d9dd9 |
| [C:\temp-new-content\continent-maps\Rejected\the-vael-full-resolution-v1.inputs.json](<C:/temp-new-content/continent-maps/Rejected/the-vael-full-resolution-v1.inputs.json>) | 984 | deb38ede6b4fdba1c970a0efff786c93bfe20fc518f89887f5396785399fe2ea |

### E. Text accompanying selected artwork

Treatment: Instructions and saved prompt text only. Selection of a painting does not approve all associated lore; no painting or preview is copied.

Proposed bucket after approval: history/map-metadata grouped by the four names

| Exact source path | Bytes | SHA-256 at discovery |
|---|---:|---|
| [C:\temp-new-content\continent-maps\Chosen\AGENTS.md](<C:/temp-new-content/continent-maps/Chosen/AGENTS.md>) | 4898 | 915249ea14747fea2041d1290853df24d0719e6c72e093c99c2a638169151baf |
| [C:\temp-new-content\continent-maps\Chosen\nacre-crown-closer-v2-terrain.prompt.txt](<C:/temp-new-content/continent-maps/Chosen/nacre-crown-closer-v2-terrain.prompt.txt>) | 800 | 677ddead08d7e2de4aa8f3719f04b5b2d9bd9d9aaacbda414e9cc509bf2c0af9 |
| [C:\temp-new-content\continent-maps\Chosen\serevain-full-resolution-v1-clean.prompt.txt](<C:/temp-new-content/continent-maps/Chosen/serevain-full-resolution-v1-clean.prompt.txt>) | 1618 | 8842d80607008035464976f262320b3eeb2ece80332ef6a30d5df076d423f814 |
| [C:\temp-new-content\continent-maps\Chosen\the-vael-full-resolution-v1.prompt.txt](<C:/temp-new-content/continent-maps/Chosen/the-vael-full-resolution-v1.prompt.txt>) | 97 | de61960cc56a50cee15577b34b6566a2b0c0b363831b09d5ac0e104ccf152e0f |

### F. Existing local pipeline metadata and adapted source copies

Treatment: Current palette/configuration and local renderer sources are useful management inputs. Existing mirrored layouts/markers are duplicates of recorded origins; do not create a second independent authority. Local configuration paths remain app-specific until approved adaptation.

Proposed bucket after approval: config; geography/renderers; history/pipeline-setup; deduplicated geography/layouts and geography/markers

| Exact source path | Bytes | SHA-256 at discovery |
|---|---:|---|
| [../Map-App/config/consolidated_inventory.json](<../../Map-App/config/consolidated_inventory.json>) | 14737 | e44c480dbb7399a122a284890206bf67c845e8eb3bd9abb6bd7fd881b6c497fe |
| [../Map-App/config/pipeline_config.json](<../../Map-App/config/pipeline_config.json>) | 992 | c955ae70a26d644af10908f31ae0e8957df51ed814c394c8b5da3491a9791149 |
| [../Map-App/config/wireframe_palettes.json](<../../Map-App/config/wireframe_palettes.json>) | 57245 | c11d4dcab341288a9ac902f8faa9b3a0b393b01268ad2647d6b6082c0e6a72db |
| [../Map-App/docs/MAP_PIPELINE_DISCOVERY.md](<../../Map-App/docs/MAP_PIPELINE_DISCOVERY.md>) | 13397 | d4955453241527f1c97601a7af4bdd71e30596484a9cee1989c4f1a81b1ee54a |
| [../Map-App/docs/PIPELINE_SETUP.md](<../../Map-App/docs/PIPELINE_SETUP.md>) | 5130 | 537f9ef5ebf5441edb6578f1baff78e6f416f7831493156940c590b106d7d6bd |
| [../Map-App/geography/layouts/Closer_Continent_Inputs.json](<../../Map-App/geography/layouts/Closer_Continent_Inputs.json>) | 1021 | 1f083581d576b769f4329a34bff9292e876e34cc812c78c41d47ec0ebee1d100 |
| [../Map-App/geography/layouts/Full_Resolution_Map_Set_v1.json](<../../Map-App/geography/layouts/Full_Resolution_Map_Set_v1.json>) | 1640 | 733bcba2d4ef9895449fb3227fd49aba602981b10ccf4e557086e6eed321ccbd |
| [../Map-App/geography/layouts/Other_Continents_Layout.json](<../../Map-App/geography/layouts/Other_Continents_Layout.json>) | 18362 | d6c99b8c74dfd8a20064322a9d54c95f68a09129063fccb774ced63a48ce05a6 |
| [../Map-App/geography/layouts/The_Vael_Continent_Layout.json](<../../Map-App/geography/layouts/The_Vael_Continent_Layout.json>) | 14535 | 555c2e5e52d7979c2432dc7d7072379347df63755c02913c43b612a8813a4304 |
| [../Map-App/geography/layouts/World_Map_Layout.json](<../../Map-App/geography/layouts/World_Map_Layout.json>) | 26839 | d1a9c75eeeedb2da5e58c851b778aa1a397858140bc5223d282852b587bfa309 |
| [../Map-App/geography/markers/Continent_Key_Markers.json](<../../Map-App/geography/markers/Continent_Key_Markers.json>) | 11811 | 51d5238704c33d8c2d1827787aed3b72cb383420e084dc04d576a62e92a5e485 |
| [../Map-App/geography/markers/Regional_Reference_Markers.json](<../../Map-App/geography/markers/Regional_Reference_Markers.json>) | 1425 | dbf7cd9b69a970711bf5ee4368cd7e620bbe361f1045dda56d274b57874a6f2b |
| [../Map-App/geography/renderers/draw-talon-try-1-wireframe.ps1](<../../Map-App/geography/renderers/draw-talon-try-1-wireframe.ps1>) | 4800 | 61cc4412a673f59066357520711aa23a9c96874bd061f1bba6fdfeca69a34f0a |
| [../Map-App/geography/renderers/render-continent-layout.ps1](<../../Map-App/geography/renderers/render-continent-layout.ps1>) | 7569 | f976f9f6aabfcc44418015a31da6f6df06efbbeadf9a951f63c6f7b8be549c0f |
| [../Map-App/geography/renderers/render-current-world-layout.ps1](<../../Map-App/geography/renderers/render-current-world-layout.ps1>) | 5345 | 3a18719aeb23e97332c15d9f9341506a9786fbec90bdad086c457ef999feb948 |
| [../Map-App/geography/renderers/render-other-continent-guides.ps1](<../../Map-App/geography/renderers/render-other-continent-guides.ps1>) | 4485 | a35932f34790534a1a3cdd0787f55892565cbb068cb907b3acd90e0a831f384c |
| [../Map-App/geography/renderers/render-wireframes.ps1](<../../Map-App/geography/renderers/render-wireframes.ps1>) | 27111 | 5eb4a4c0cda67c1c7cafe66cf8b2d7053be08be398d39da38227630c818c0153 |
| [../Map-App/outputs/manifests/setup_validation.json](<../../Map-App/outputs/manifests/setup_validation.json>) | 8326 | 73cbf366d29329a638440356027cd0ecd00cc8d50a8c4b49ee595b18a11cc563 |
| [../Map-App/scripts/consolidate_assets.py](<../../Map-App/scripts/consolidate_assets.py>) | 6847 | d54de5dcd758e1872a0eb5ef7cfa13b1d1730ac83969c4f5cf354cb765f53086 |
| [../Map-App/scripts/extract_wireframe_palettes.py](<../../Map-App/scripts/extract_wireframe_palettes.py>) | 13377 | 6f0686793333f695eff81bb5e97754ff0e68148411eaf3db4a986a2c41cadd82 |
| [../Map-App/scripts/verify_setup.py](<../../Map-App/scripts/verify_setup.py>) | 7932 | 8452bdc7aadd19e1ed989b3d9673491b89fbb0f6b2e5183d70f05a4072e50840 |

### G. Backend and map-authoring reference sources

Treatment: Reference-only for the app/map authoring interface. Not geographic authority and not an instruction to call any endpoint.

Proposed bucket after approval: history/pipeline-setup/reference, only if included in approval

| Exact source path | Bytes | SHA-256 at discovery |
|---|---:|---|
| [C:\Work\DungeonDraft\Asset_Storage\Vael\ANTIGRAVITY-GEMINI-VERTEX-HANDOFF.md](<C:/Work/DungeonDraft/Asset_Storage/Vael/ANTIGRAVITY-GEMINI-VERTEX-HANDOFF.md>) | 9796 | a1cf179a834799b84ef89d41462cc843d7c0a239ee0196243488c5a75f2488c3 |
| [C:\Work\DungeonDraft\Maps\Regional\REGIONAL_MAP_PROMPT_GUIDE.md](<C:/Work/DungeonDraft/Maps/Regional/REGIONAL_MAP_PROMPT_GUIDE.md>) | 10227 | ebda6bc9d64353017eb029729bbb3f8da084236fb5a2ee51d26bb38fbd33f00c |
| [C:\Work\DungeonDraft\Maps\WS\scripts\vertex_generate.py](<C:/Work/DungeonDraft/Maps/WS/scripts/vertex_generate.py>) | 7518 | eeb4e2bd781f345f63bdea05cc7caead008b029455da4ce7996c8ee1ec738f35 |

### H. Optional text-only style-research management records

Treatment: Optional historical research, not required world lore. This lists top-level definitions, summaries, code, scores and feedback in the four specified research folders; trial-image directories, embedded image requests and raw image responses are excluded. No experiments are resumed.

Proposed bucket after approval: history/style-research, only if included in approval

| Exact source path | Bytes | SHA-256 at discovery |
|---|---:|---|
| [C:\temp-new-content\continent-maps\Style-Tests\AGENTS.md](<C:/temp-new-content/continent-maps/Style-Tests/AGENTS.md>) | 1591 | 4a4961db8eec5f81093df535495f5d5e3ae10cc12806ba0e1a3d1222b7b6acfb |
| [C:\temp-new-content\continent-maps\Style-Tests\prepare_serevain_experiment_v1.py](<C:/temp-new-content/continent-maps/Style-Tests/prepare_serevain_experiment_v1.py>) | 33395 | 89ee579acbba708295c39004a28e99e9b74a7c08a34b7f9b1cf22b7786c71738 |
| [C:\temp-new-content\continent-maps\Style-Tests\Serevain-v1\baseline.prompt.txt](<C:/temp-new-content/continent-maps/Style-Tests/Serevain-v1/baseline.prompt.txt>) | 1310 | fd29b41775da83c535941edfa6a8d9fece56a96c6860bb9ca4c71c251a1c3a57 |
| [C:\temp-new-content\continent-maps\Style-Tests\Serevain-v1\conditions.json](<C:/temp-new-content/continent-maps/Style-Tests/Serevain-v1/conditions.json>) | 111296 | 19ec341e709ca812dfdffd4123066a53f51c42f73a51c45d5fd815c59d3f630a |
| [C:\temp-new-content\continent-maps\Style-Tests\Serevain-v1\confirmation_selection.json](<C:/temp-new-content/continent-maps/Style-Tests/Serevain-v1/confirmation_selection.json>) | 525 | e2805f4b49dd9d7f54ca093540d89927f3bff70d444bba747b70b23f9850f28a |
| [C:\temp-new-content\continent-maps\Style-Tests\Serevain-v1\input_manifest.json](<C:/temp-new-content/continent-maps/Style-Tests/Serevain-v1/input_manifest.json>) | 2468 | 6e894c35576626f40fc6ff16d83c01c7bffdeb74fac3efec93acb1d8f83c7a53 |
| [C:\temp-new-content\continent-maps\Style-Tests\Serevain-v1\preparation_summary.json](<C:/temp-new-content/continent-maps/Style-Tests/Serevain-v1/preparation_summary.json>) | 313 | e5bbefef9359859e2c9c43b159b3d4e23b9f237f58fbf1b363c9cb8fb128b79b |
| [C:\temp-new-content\continent-maps\Style-Tests\Serevain-v1\preparation_verification.json](<C:/temp-new-content/continent-maps/Style-Tests/Serevain-v1/preparation_verification.json>) | 365 | 787f67fff834dbf10003cc18c0f98dbaef86480b19595dab3b5bda5030f51fd9 |
| [C:\temp-new-content\continent-maps\Style-Tests\Serevain-v1\render_matrix.csv](<C:/temp-new-content/continent-maps/Style-Tests/Serevain-v1/render_matrix.csv>) | 14292 | 971e63d4078ad1090c459a84e23cd3b43e65632b47262c96592a6c678ba750fc |
| [C:\temp-new-content\continent-maps\Style-Tests\Serevain-v1\request_settings.json](<C:/temp-new-content/continent-maps/Style-Tests/Serevain-v1/request_settings.json>) | 1117 | c9686baf396fa732c2c1ce222b5fd033996b6491f6260501104f7996ca6a80a2 |
| [C:\temp-new-content\continent-maps\Style-Tests\Serevain-v1\review_regions.json](<C:/temp-new-content/continent-maps/Style-Tests/Serevain-v1/review_regions.json>) | 899 | 09bb56ab40026e3f100c05e3160b81f6abb5c62b1cff56ddc03e33e9e4e401e0 |
| [C:\temp-new-content\continent-maps\Style-Tests\Serevain-v1\run_trials.py](<C:/temp-new-content/continent-maps/Style-Tests/Serevain-v1/run_trials.py>) | 6457 | 5542de884dd27702bb9db5d0290607fb577746b3d2b64a9943657f9c81a9d495 |
| [C:\temp-new-content\continent-maps\Style-Tests\Serevain-v1\scorecard.csv](<C:/temp-new-content/continent-maps/Style-Tests/Serevain-v1/scorecard.csv>) | 1567 | f6f300edaeb5c5ffefbe576cf84ddb119bfb295121ccbe8b0d153fa4996cd6c8 |
| [C:\temp-new-content\continent-maps\Style-Tests\Serevain-v1\terms.json](<C:/temp-new-content/continent-maps/Style-Tests/Serevain-v1/terms.json>) | 23069 | ffd947f54c697e6d5e75b11b62c8f2f523cd5a5ba095147fd11c707021c50606 |
| [C:\temp-new-content\continent-maps\Style-Tests\Serevain-v1\TEST_PLAN.md](<C:/temp-new-content/continent-maps/Style-Tests/Serevain-v1/TEST_PLAN.md>) | 13841 | ce47c4ef41d0228308ff325623567a95cc530aa469005458797b86c3d142e904 |
| [C:\temp-new-content\prompt-term-test\AGENTS.md](<C:/temp-new-content/prompt-term-test/AGENTS.md>) | 1318 | 6f3d6b5ccb94171e5471c2d61147dbfcfc82961a2a03aa663e39c6de192e02b4 |
| [C:\temp-new-content\prompt-term-test\ANALYSIS.md](<C:/temp-new-content/prompt-term-test/ANALYSIS.md>) | 11517 | e541ed038919e1351ef1b3eff4aa0b3f99c117934aa9d8a8b426f4ec9e4ec64f |
| [C:\temp-new-content\prompt-term-test\baseline.prompt.txt](<C:/temp-new-content/prompt-term-test/baseline.prompt.txt>) | 1308 | c3ff11fb785a948b6dc99e50c58489d91984092f9b7f23047e801bf85ba440ca |
| [C:\temp-new-content\prompt-term-test\chat_publication_log.json](<C:/temp-new-content/prompt-term-test/chat_publication_log.json>) | 469 | d3dff05c974876b8bab50e1edc3837b5337f6e45f430ca7818919e9a7c102e97 |
| [C:\temp-new-content\prompt-term-test\conditions.json](<C:/temp-new-content/prompt-term-test/conditions.json>) | 108011 | 67be2bdb29d930a1c992a3e1303bf8f29a12a2a21bf1deac29aabf2b13ef6aba |
| [C:\temp-new-content\prompt-term-test\confirmation_selection.json](<C:/temp-new-content/prompt-term-test/confirmation_selection.json>) | 712 | b82e0ce9dcf8a0b042b445b5673b31a649c060903e49374d355524d758f36497 |
| [C:\temp-new-content\prompt-term-test\execution_state.json](<C:/temp-new-content/prompt-term-test/execution_state.json>) | 750 | 96dac896ee69375a067cf3ce8e62f6bae8e4e96253b02bae79d97c550b8f7ed9 |
| [C:\temp-new-content\prompt-term-test\grounded-baselines-01\AGENTS.md](<C:/temp-new-content/prompt-term-test/grounded-baselines-01/AGENTS.md>) | 883 | 9dc5c015c8f6193db546dbb50ef12b2b09626104afb7eca3f20e9a05de902ab1 |
| [C:\temp-new-content\prompt-term-test\grounded-baselines-01\B01.prompt.txt](<C:/temp-new-content/prompt-term-test/grounded-baselines-01/B01.prompt.txt>) | 1712 | 0a781563b1cbfd3731c8372dd388004c513694e8016ca952328337ddf27541d0 |
| [C:\temp-new-content\prompt-term-test\grounded-baselines-01\B02.prompt.txt](<C:/temp-new-content/prompt-term-test/grounded-baselines-01/B02.prompt.txt>) | 1768 | c212231b8330310a7cc9aff7c78030a57ea7667ab2320e9ae3525bb8dc610b74 |
| [C:\temp-new-content\prompt-term-test\grounded-baselines-01\B03.prompt.txt](<C:/temp-new-content/prompt-term-test/grounded-baselines-01/B03.prompt.txt>) | 1769 | 1d91191159dd34a0b472d7ed134c2b0e13138417b90fc19975512b50ac3aa55e |
| [C:\temp-new-content\prompt-term-test\grounded-baselines-01\B04.prompt.txt](<C:/temp-new-content/prompt-term-test/grounded-baselines-01/B04.prompt.txt>) | 1776 | fb68f3b9ad3d778127e61f1694ffd33e4cbac2dbd6376b6add0ef693e69ade14 |
| [C:\temp-new-content\prompt-term-test\grounded-baselines-01\candidates.json](<C:/temp-new-content/prompt-term-test/grounded-baselines-01/candidates.json>) | 9404 | 47602eaede5a476768ea52e04755f101c367b82c9430480ab2a964838c86d4d8 |
| [C:\temp-new-content\prompt-term-test\grounded-baselines-01\common-geography.txt](<C:/temp-new-content/prompt-term-test/grounded-baselines-01/common-geography.txt>) | 1597 | f5f45cb162fb49efdf192120bfc171143610d99bcf32b6e071629cd358a39c0f |
| [C:\temp-new-content\prompt-term-test\grounded-baselines-01\INDEX.md](<C:/temp-new-content/prompt-term-test/grounded-baselines-01/INDEX.md>) | 3682 | fb23272b1cbcf2546dbe645e9a6a606662a423cc6f69b0e580bc67d47e79170c |
| [C:\temp-new-content\prompt-term-test\grounded-baselines-01\observations.json](<C:/temp-new-content/prompt-term-test/grounded-baselines-01/observations.json>) | 2677 | 79bcd2ba58a13b7ce19d7c9413a1bf93a6e004ea53f9ed81b3b3488ea16eda31 |
| [C:\temp-new-content\prompt-term-test\grounded-baselines-01\run_baselines.py](<C:/temp-new-content/prompt-term-test/grounded-baselines-01/run_baselines.py>) | 6774 | b7749aa12528976c6478580a2c2eb94bdc196c480fa2d08e0e8d664a8f0dba5d |
| [C:\temp-new-content\prompt-term-test\grounded-baselines-01\user_feedback.json](<C:/temp-new-content/prompt-term-test/grounded-baselines-01/user_feedback.json>) | 303 | e902b15c86749ab341352e30ef90cc3df863b9e15f95d86fd6cdebc189b819f5 |
| [C:\temp-new-content\prompt-term-test\INDEX.md](<C:/temp-new-content/prompt-term-test/INDEX.md>) | 9465 | 87b01542f3e9e898ea39ea088f50945f53e03bb4a90d8f7a88df1684e3e99015 |
| [C:\temp-new-content\prompt-term-test\input_manifest.json](<C:/temp-new-content/prompt-term-test/input_manifest.json>) | 2384 | 5f4ede120c1e0db0a22127cad1c0eb1d6cc055c7ef51c92b68ec99ac855e361a |
| [C:\temp-new-content\prompt-term-test\observations_confirmations.json](<C:/temp-new-content/prompt-term-test/observations_confirmations.json>) | 1182 | c63ef059e2d7311cc9e3a52fc6dd67eadb871bc986d20f79e2d8696dae6194e2 |
| [C:\temp-new-content\prompt-term-test\observations_root.json](<C:/temp-new-content/prompt-term-test/observations_root.json>) | 1342 | 3b7ae1eb4d795ffef5164e240b6a797bbcec71843eb4b75b95087534f290bbd1 |
| [C:\temp-new-content\prompt-term-test\observations_terms.json](<C:/temp-new-content/prompt-term-test/observations_terms.json>) | 23860 | 01a020a78536c6192daa827f95a6bfd634adae4a2ddfdaedafc49cb4ec625208 |
| [C:\temp-new-content\prompt-term-test\PAUSED_BY_USER.txt](<C:/temp-new-content/prompt-term-test/PAUSED_BY_USER.txt>) | 106 | 12bcba6085a978f3b7537770b742c7699bb7ad3c1566b3bde5a1eec3bf509073 |
| [C:\temp-new-content\prompt-term-test\preparation_summary.json](<C:/temp-new-content/prompt-term-test/preparation_summary.json>) | 348 | 633ba81da53d78fb1df4c57b6614316c95a8ff7e7522a12b452a33a726888263 |
| [C:\temp-new-content\prompt-term-test\preparation_verification.json](<C:/temp-new-content/prompt-term-test/preparation_verification.json>) | 353 | a17d2baada7db120cebd0ad103beffced2f5d9b5ba139e2ba033db171f329868 |
| [C:\temp-new-content\prompt-term-test\render_matrix.csv](<C:/temp-new-content/prompt-term-test/render_matrix.csv>) | 11318 | b50da0e9e7988a7508b33eb99dc6bc29a5e710a0bba038424eaeed313061d699 |
| [C:\temp-new-content\prompt-term-test\repeat_findings.json](<C:/temp-new-content/prompt-term-test/repeat_findings.json>) | 4813 | 2ec3956f36c77842b09e649999b4bc6fb862304ac0997ca336be2b77c69edefa |
| [C:\temp-new-content\prompt-term-test\request_settings.json](<C:/temp-new-content/prompt-term-test/request_settings.json>) | 1264 | ab71e3f27897a4c04106df4ca0ba876169d9a715c84f4972b72d948564f3dfd9 |
| [C:\temp-new-content\prompt-term-test\review_regions.json](<C:/temp-new-content/prompt-term-test/review_regions.json>) | 857 | 23befa111bf8c9f8b19529383c5c0986f831275f76cf89427d060567dc15d089 |
| [C:\temp-new-content\prompt-term-test\run_trials.py](<C:/temp-new-content/prompt-term-test/run_trials.py>) | 8147 | 85401145ee7aed2bdbd762ecf6e6d983c961852b20eb74dab4b69a63c026e7cb |
| [C:\temp-new-content\prompt-term-test\scorecard.csv](<C:/temp-new-content/prompt-term-test/scorecard.csv>) | 9492 | 5ceade55637f5007110ea9c47eaeb29ba426345574234a5adfb293fcb9421725 |
| [C:\temp-new-content\prompt-term-test\target_profile.json](<C:/temp-new-content/prompt-term-test/target_profile.json>) | 2072 | 7f7ed4d0edbe796c94105b36b4fb0257f3fd82928683f7f87192bc9330b130ba |
| [C:\temp-new-content\prompt-term-test\terms.json](<C:/temp-new-content/prompt-term-test/terms.json>) | 22542 | f5e7c8e449d78c37db3fd2afccc2109292d74c48c01fbfa55abebadc7e504baa |
| [C:\temp-new-content\prompt-term-test\test_index.py](<C:/temp-new-content/prompt-term-test/test_index.py>) | 4178 | 91841f410a289a6dc667f6aea1f7f101961c65de2e9f22dcc780614a77d8a5db |
| [C:\temp-new-content\prompt-term-test\TEST_PLAN.md](<C:/temp-new-content/prompt-term-test/TEST_PLAN.md>) | 14509 | a2388f4334b72293e1dd8ba0aff44e2d04aaace3ebd972c0a6fe7152d7481711 |
| [C:\temp-new-content\prompt-term-test\write_analysis.py](<C:/temp-new-content/prompt-term-test/write_analysis.py>) | 9007 | 0570cde118efcb51c10943c4d00f1d10714f2dddd8dff1c73565c99827f1073c |

## Audit completion and approval boundary

The source appendix identifies 186 existing text/code files across the specified groups, including mirrored and optional records; this is not a unique-place count or a claim that every source is authoritative. SHA-256 values describe the files observed during discovery and must be rechecked when an approved copy is performed.

No listed source file has been copied or edited for this documentation task. No map image has been retained, regenerated or selected by this plan. The Lore Catalog was inspected read-only for schema/routing references and remains external. Dedicated Vey adventure files are excluded. Copying and any mixed-source extraction await owner approval.
