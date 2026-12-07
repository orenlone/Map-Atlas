# Playable atlas reconciliation — 3 December 2026

The owner authorized the authoring agent to resolve the discrepancies it created, using the recorded owner decisions and campaign usability rather than returning routine geographic decisions to the owner. This is the current reconciliation record. Historical migration reports and old image coordinates remain provenance.

## Authority and current use

The shared world plan supplies lore and regional relationships. Current continent layouts supply schematic geography and embed a generic Map App `map_specification`; the world overview is derived by uniform transforms of those same coasts. The location register supplies stable identities, current land membership, campaign positions and travel access. No surveyed-mile claim is made: the GM can set journey duration for the campaign. Exact forest hues are presentation choices.

## Resolved discrepancies

- Implemented Avarra’s southeast amendment in the active geometry: central river islands remain; coastal hills are connected; cave, ruins, bone yard and cemetery have dry overland tracks connected to Fen Lantern. The old “needs reconciliation” flag is cleared.
- Clipped terrain to all four landmasses, repaired offshore river/road points and brought the Nacre lower-shelf refuge onto its actual land. Added Khar Dorum’s already-established source lake and outlet. Nacre streams now descend from the high spine toward outer-coast outlets, with shelf cisterns rather than an invented harbor.
- Removed private adventure labels from the active Vael geometry while retaining the world’s public terrain, settlement and road relationships. Eagle’s Nest has multiple approaches on a continuous mountainside; its customs bridge crosses a local ravine, not Needlewash Gorge itself.
- Corrected the global no-sailing flag. Ordinary mainland river/coastal travel exists; the Nacre Crown alone lacks a maintained sea approach.
- Preserved all 140 S-series IDs and seven hubs. S075–S077 and S079–S080 are placed on Serevain; S078 belongs at The Vael’s Nacre departure shore. S071 retains its paired opposite-shore component. Source number ranges no longer incorrectly determine land membership.
- Supplied schematic campaign anchors and local access for the full register, retaining mobile/waterborne and subterranean meanings. Added ordinary ground/water travel alongside the existing airship routes. The amended Avarra sites are descriptive map features, not extra invented settlements inflating the 140-place count.
- Refreshed the register’s source hash/line references and active derivative hashes. Historical hashes retain their provenance role. Old raster-marker coordinates are explicitly historical and are not reused as new-map coordinates.
- Separated ordinary physical meaning from a map’s name: inhabited Serevain caves are not surface blight; the localized Harrowed disturbance stays localized; Nacre cloud forest is woodland rather than a blanket of painted clouds or extensive farmland.

Current small-place membership is 41 on The Vael, 34 on Avarra, 45 on Serevain and 20 on the Nacre Crown. The source-ID blocks are retained intact; the world still has 140 small places and seven hubs.

## Verification

`tools/validate_atlas.py` checks the actual generic Map App schema/geometry validator for all four embedded specifications, coast/terrain/route/anchor containment, stable IDs, membership, source hashes and lines, travel references and world reachability, world/continent coastline agreement, non-overlapping landmasses, sailing rules and active Markdown links. `tools/reconcile_atlas.py` records the reproducible correction/derivation logic. Neither contacts image services or writes the external Lore Catalog.

Current geometry is ready for map preparation; it is not waiting on the owner to supply missing routine coordinates. Deliberate story mysteries and unassigned canonical NPC identities remain story matters, not discrepancies blocking campaign use.

Final result: **878 checks pass with no reported discrepancies in the checked active data**. Repeating reconciliation leaves the seven core data/source files byte-identical. All four embedded map specifications pass the actual generic renderer contract, and all 167 registered hubs, small places, terminals and descriptive hill features belong to the connected travel graph. The count includes the final artwork/provenance links added to the Atlas entry page.

## Avarra artwork and rendering route

The corrected specification was submitted by the agent to the Map App, job `job-296bcf634cd19ee3d244f86c`. ChatGPT built-in image generation rendered the Python guide and accepted data. One targeted refinement reduced oversized symbols and replaced rigid canal-like guide strokes with natural river banks, retaining the two central islands and southeastern dry routes. The selected PNG, both original image versions and their prompt record are now retained under `../LIVE/resources/library/historical-renders/avarra` relative to the Atlas root. The selected file is `chatgpt-avarra-v2.png`; `chatgpt-render.json` preserves the original prompts. The retired application/job is provenance only and is not needed to access these files. The move on 5 December 2026 preserved all three files byte-for-byte.

The result is native **1536 × 1024**; it was not enlarged or falsely labeled 4K. Those prototype import/registration behaviors are historical, not dependencies or instructions for the current app. LIVE owns the current workflow: it preserves returned images in each job’s renders folder without automatic scale correction. Vertex remains disabled. No Vertex or paid CLI/API request was made during the original correction pass.
