# Consolidated map pipeline setup

Completed 2026-11-30 under `../Map-App`. All requested directories exist. Setup made **zero Vertex image-generation requests and zero compiler requests**. No original source files under `C:\temp-new-content` or `C:\Work` were edited or deleted.

## Configuration and provenance

- [pipeline_config.json](../../../../Map-App/config/pipeline_config.json) contains the owner's exact project, model, endpoint, executable paths, compiler URL and generation defaults. These settings are stored only; no endpoint was contacted or authenticated during setup.
- [consolidated_inventory.json](../../../../Map-App/config/consolidated_inventory.json) records **19 copied inputs**: one style anchor, five layouts/manifests, two marker files, six wireframes and five renderers.
- Every initial copy matched the original's SHA-256. `original_sha256` and `original_byte_size` describe the original; `copy_sha256` records the verified initial copy; `sha256` and `byte_size` describe the current local file. Only the five copied PowerShell renderers were subsequently adapted. All 19 originals were hash-verified again after adaptation.
- [wireframe_palettes.json](../../../../Map-App/config/wireframe_palettes.json) documents five existing renderer profiles and 50 layout region-color records, with exact hex/RGB colors, symbol sizes, stroke conventions and local source evidence. It preserves historical palette differences rather than recoloring anything.

## Local renderer interfaces

All five scripts under `../Map-App/geography/renderers` accept:

```text
-OutputDirectory PATH   Optional; defaults to ../Map-App/geography/wireframes
-Overwrite              Explicit opt-in to replace existing local outputs
```

Without `-Overwrite`, existing outputs are preserved and the renderer stops before writing them. Output directories must remain inside the app workspace. JSON-driven renderers read only sibling `geography\layouts`. The legacy atlas renderer and local Talon guide retain their embedded geometry; neither needs an external source file.

The consolidated Vael wireframe is named `geography\wireframes\vael-generation-wireframe.png`. It is the verified byte-identical copy of the existing `The_Vael_Continent_Generation_Wireframe.png`; no replacement needed to be generated during consolidation.

Example offline render into a new, app-local folder:

```powershell
pwsh -NoProfile -File '../Map-App/geography/renderers/render-continent-layout.ps1' -OutputDirectory '../Map-App/outputs/manifests/my-vael-check'
```

## Offline verification

```powershell
python -B '../Map-App/scripts/verify_setup.py'
python -B '../Map-App/scripts/verify_setup.py' --render-smoke --verify-originals
```

The first command checks consolidated files without depending on original source folders. The second additionally reads originals to verify their hashes and runs local wireframe renderers in fresh folders under `outputs\manifests`. Neither makes network requests.

[setup_validation.json](../../../../Map-App/outputs/manifests/setup_validation.json) records the completed verification: 19 consolidated assets, all five renderers, and 19 generated local validation images including the atlas contact sheet. All five clean world/continent generation wireframes match the copied baselines pixel-for-pixel. The annotated world reference chart does **not** match its historical PNG pixel-for-pixel; the copied reference remains unchanged, and the regenerated version is isolated in its validation folder. This setup did not attempt to redesign or reconcile that historical annotation difference.

To rebuild only the palette documentation from consolidated sources:

```powershell
python -B '../Map-App/scripts/extract_wireframe_palettes.py'
```

`scripts\consolidate_assets.py` is the one-time ingestion utility. It intentionally knows original source paths for copying/provenance; the runtime wireframe renderers do not depend on those folders. Re-running ingestion will refuse an existing inventory. Its `--finalize` mode rechecks original hashes and refreshes the current hashes of adapted renderer copies.

## Boundaries retained for the app developer

- Historical path strings inside copied layout/marker/manifests are preserved verbatim so their hashes remain identical. They are provenance or unresolved references, not automatically usable local master paths.
- The marker records reference older map masters. This task did not copy production map masters, migrate markers, or generate overlays; `outputs\masters`, `outputs\previews` and `outputs\keyed` remain available for future work.
- No Vertex caller or image-generation execution command was added; the requested setup consolidates geometry, assets, renderers and configuration only.
- The compiler URL is configured but has not been tested. No SDK installation, authentication change, image request or Lore Catalog ingestion was performed.
- Keep current owner corrections separate from historical geography embedded in the copied documents. In particular, Avarra's southeast correction remains outstanding; copying its older layout does not approve obsolete island/delta geography.
