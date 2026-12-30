# Severed Valleys map atlas

Internal data paths are relative to this workspace root; Markdown links are
relative to their document. See [portable path conventions](docs/portable-paths.md).

This workspace is the local home for world lore, locations, biomes, topography, travel and map-management metadata for **The Vael, Avarra, Serevain and The Nacre Crown**. `../LIVE` contains the current geographic-preparation application and separate prompt compiler.

- Main world lore: [sources/shared/world-plan.md](sources/shared/world-plan.md)
- World background: [sources/shared/world-background.md](sources/shared/world-background.md)
- Location/transport index: [locations/location_register.json](locations/location_register.json)
- Public landmarks: [landmark register](locations/landmark_register.json) and [descriptions](sources/the-vael/landmarks.md).
- Curated form metadata: [intake-v2.json](metadata/intake-v2.json), including region/biome/subject relationships and rendering text. This lookup export does not replace assembly-AI research of a map's relevant sources.
- World-facing configuration and source precedence: [config/atlas-config.json](config/atlas-config.json)
- Required Avarra correction: [sources/avarra/southeast-amendment.md](sources/avarra/southeast-amendment.md)
- Regional geography: [sources/the-vael/regional-geography.md](sources/the-vael/regional-geography.md)
- Current Vael layout amendment: [sources/the-vael/vael-layout-amendment-2026-12-29.md](sources/the-vael/vael-layout-amendment-2026-12-29.md)
- The Vael v3 [generation wireframe](geography/wireframes/the-vael/vael-v3-generation-wireframe.png) and [geography chart](geography/wireframes/the-vael/vael-v3-reference-chart.png).
- Northern Arctic continent placeholder (`Noreval — The Unlit North` & `The Frost-Neck`): [sources/noreval/README.md](sources/noreval/README.md)
- Recovered legacy-source detail: [alpine cluster source review](docs/regional-cluster-source-review.md), including additional environment descriptions and source-retirement findings.
- Migration provenance: [manifests/metadata-migration.json](manifests/metadata-migration.json) and [manifests/world-extracts.json](manifests/world-extracts.json)

Use local lore and geography for ongoing work. External old paths in history/manifests record provenance and are not runtime dependencies. Historical prompts/scripts are source evidence, not instructions to execute or accepted new lore. The active layouts incorporate the applicable owner amendments, including the Vael revision of 29 December 2026. Each continent layout now embeds a validated `map_specification` for the generic Map App. Avarra’s southeast amendment is implemented; use that current geometry rather than reconstructing it from historical paintings.

Map preparation uses copied data inside this Atlas. Existing matched entries, including H1 Eagle's Nest, contain the full reviewed geographic record directly in canonical_record; they are updated entries, not external Catalog links. Original source paths/IDs are provenance only. Vey adventure plots, NPC dossiers and private room records are excluded; the source Catalog remains unchanged.

## Current playable edition

[Historical Avarra render provenance](docs/atlas-consistency-audit.md#avarra-artwork-and-rendering-route). The stored layouts and source corrections govern current map preparation; an old painting is not required.

All 140 S-series identities and seven hubs are retained. The register supplies current land assignments, schematic campaign anchors and access connections; original number ranges do not determine continent membership. The four Avarra hill sites are included as descriptive terrain features. The world overview uses uniform transforms of the same continent geometry. Ordinary mainland sailing remains possible; the Nacre Crown alone lacks a maintained sea harbor.

Run `../LIVE/.venv/Scripts/python.exe -I -B tools/validate_atlas.py` from this Atlas folder for the consistency checks. See [the reconciliation audit](docs/atlas-consistency-audit.md) for resolved discrepancies and the current authority chain. Historical migration records and old image-coordinate keys are provenance, not new-map inputs.


## Reviewed Catalog geography — 4 December 2026

The owner-approved extraction adds [38 copied shared-schema geographic records](sources/lore-catalog/README.md), their [identity and settlement index](locations/geography-record-index.json), source hashes and two full geographic authority rulings. The existing Alpine entry is also completed locally under the same schema, giving 39 indexed geographic records and ten directly updated existing entries. The source Lore Catalog is unchanged. Earlier migration statements about not copying Catalog records describe that earlier pass; this later reviewed projection is now part of the Atlas.

Blackwood Basin and its forest/sites, Reliquary Road, the Alpine settlements, Harrowed Verge and both distinct elven ruin areas are available to geographic research. Existing IDs and accepted spatial anchors are retained. Drowned Coast is now placed on The Vael northeast of The Harrowed Verge per the 29 December 2026 amendment; Ashen Wastes keeps unassigned world placement. Specific source gaps, draft statuses, private exclusions and schema differences are recorded in the linked extraction guide. The Vael’s current layout and registers provide schematic map positions and area footprints.

The source records use exact copies of the Lore Catalog's location/common schemas. `metadata/intake-v2.json` is the derived map-request lookup export; it does not replace these records or the assembly AI's map-specific research. Missing `manuscripts/` and absent Area records were not reconstructed. Apply the retained owner rulings before old sector terminology in source prose.
