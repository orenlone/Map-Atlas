# Local map-pipeline discovery

Discovery date: 2026-11-30.

Read-only discovery completed. **`../Map-App` exists and was empty when inspected.** No files were edited and no image-generation requests were sent during discovery. The existing pipeline is reusable, but several paths and geographic notes are stale. This report was subsequently saved at the owner's request under `C:\Maps-App\docs`; note the distinction between the original discovery target `../Map-App` and the requested report destination `C:\Maps-App`.

## 1. Vertex AI / GCP caller

**Primary implementation:** [C:\Work\DungeonDraft\Maps\WS\scripts\vertex_generate.py](C:/Work/DungeonDraft/Maps/WS/scripts/vertex_generate.py)

```python
get_auth_token()
encode_image(image_path, max_dim=2048)
build_payload(prompt_text, references, aspect_ratio="3:2", image_size="4K")
run_generation(payload, output_path, preview_path=None)
main()
```

`references` is a list of `(image_path, label_text)` pairs. `run_generation()` writes the image and optional preview; it does not return the image.

**CLI:**

```text
py -B vertex_generate.py
  (--prompt TEXT | --prompt-file PATH)
  [--ref IMAGE_PATH LABEL]                 repeatable
  [--aspect-ratio {3:2,2:3,16:9,1:1}]       default: 3:2
  [--image-size TIER]                      default: 4K
  --output PATH
  [--preview PATH]
  [--preview-dir PATH]
```

**Authentication:** runs the following executable with `auth print-access-token`, then sends the token as an OAuth bearer header:

```text
C:\Users\Internet Outreach\AppData\Local\Google\Cloud SDK\google-cloud-sdk\bin\gcloud.cmd
```

**Project:** `agro-5noh` · **Location:** `global` · **Model:** `gemini-3.1-flash-image`

**Exact endpoint:**

```text
https://aiplatform.googleapis.com/v1/projects/agro-5noh/locations/global/publishers/google/models/gemini-3.1-flash-image:generateContent
```

**Request structure:**

```json
{
  "contents": [{
    "role": "user",
    "parts": [
      {"text": "PROMPT"},
      {"text": "Image 1: REFERENCE LABEL"},
      {"inlineData": {"mimeType": "image/png", "data": "BASE64"}}
    ]
  }],
  "generationConfig": {
    "imageConfig": {"aspectRatio": "3:2", "imageSize": "4K"}
  }
}
```

The caller uses standard-library `urllib.request`, with a **240-second timeout**, and saves the first image from the first candidate.

**Important implementation details:**

- The normal `build_payload()` converts references to **JPEG, quality 95, maximum dimension 1536**. This must be bypassed when preserving full-resolution PNG inputs; the later batch scripts demonstrate inserting original PNG bytes directly.
- The base caller has **no retry loop** and can overwrite an existing output filename.
- Its success message says “4K” even for smaller requests. The app should inspect actual returned dimensions.
- Masks currently travel as ordinary reference images. There is **no dedicated mask/inpainting argument** in this caller.

**Other callers worth reusing or inspecting:**

| File | Interface/purpose |
|---|---|
| [run_clean_restyle.py](C:/Work/DungeonDraft/Maps/WS/scripts/run_clean_restyle.py) | Fixed-path standalone example; no CLI arguments. |
| [run_trials.py](C:/temp-new-content/prompt-term-test/run_trials.py) | `--ids ID [ID…]`, `--execute` or `--dry-run`; automatic identical-request HTTP 429 retries with 30–60-second backoff. |
| [run_baselines.py](C:/temp-new-content/prompt-term-test/grounded-baselines-01/run_baselines.py) | Four fixed candidates; full PNG input, 1K requests, automatic 429 backoff. Executing it can generate images. |
| [generate-other-continent.py](C:/temp-new-content/continent-maps/Rejected/generate-other-continent.py), [refine-closer-continent.py](C:/temp-new-content/continent-maps/Rejected/refine-closer-continent.py) | Historical production wrappers; positional `avarra`, `serevain`, or `nacre`. |
| [finish-map-pass.py](C:/temp-new-content/continent-maps/Rejected/finish-map-pass.py) | Historical refinement/improvement pipeline with task-specific modes. |

## 2. Lore, layout and marker data

These are existing formats, **not one unified schema**. Coordinates describe composition rather than geographic distances.

| Exact file | Structure |
|---|---|
| [World_Map_Layout.json](C:/temp-new-content/world-maps/World_Map_Layout.json) | `canvas:[1600,1100]`, `continents[]`, `source`, `relationships[]`, `seavoyages`. Each continent has `key,name,coastline,regions,ridges,rivers,hubs,minor_sites`. |
| [The_Vael_Continent_Layout.json](C:/temp-new-content/continent-maps/Rejected/The_Vael_Continent_Layout.json) | `canvas:[100,80]`, `coastline`, `regions[]`, `ridges`, `rivers[]`, `roads[]`, `sites[]`, `eastern_district`, `authority`. Sites are `[code,name,x,y]`; rivers/roads are `{name,points}`. |
| [Other_Continents_Layout.json](C:/temp-new-content/continent-maps/Rejected/Other_Continents_Layout.json) | `continents[]`, `source`, `output`. Each continent has `key,name,coastline,ridges,rivers,regions,hubs,sites,notes`. |
| [Continent_Key_Markers.json](C:/temp-new-content/map-keys/Continent_Key_Markers.json) | `status`, `maps:[{key,name,source,transform_from_previous_preview,markers:[{code,name,previous_preview_xy,notes}]}]`. **52 markers:** Vael 28; others eight each. |
| [Regional_Reference_Markers.json](C:/temp-new-content/map-keys/Regional_Reference_Markers.json) | Eleven `[code,name,x_percent,y_percent,notes]` tuples, measured from the top-left. |
| [Closer_Continent_Inputs.json](C:/temp-new-content/continent-maps/Rejected/Closer_Continent_Inputs.json) | Crop records: `{key,source,input,source_size,crop_box,preview_crop}`. Crop boxes use `[left,top,right,bottom]`. |
| [Full_Resolution_Map_Set_v1.json](C:/temp-new-content/continent-maps/Rejected/Full_Resolution_Map_Set_v1.json) | Historical master manifest containing paths, dimensions, SHA-256 hashes and source-verification flags. |

Geometry conventions:

```text
Point:       [x,y]
Polygon:     [[x,y], ...]
Polyline:    [[x,y], ...]
Region:      {name OR kind, color:"#hex", points:[...]}
Hub/site:    {name, position:[x,y]}
```

**Marker overlays:** [overlay-continent-keys.py](C:/temp-new-content/map-keys/overlay-continent-keys.py) uses Pillow and `C:\Windows\Fonts\arialbd.ttf`. It creates transparent overlays, separate keyed copies, previews, CSV and verification records. Codes are **A = Vael, B = Avarra, C = Serevain, D = Nacre**.

Marker coordinates reference **1600×1073 previews**. The script scales/crop-transforms them to the master, then offsets labels by **+32, −24 pixels**. Circles default to radius 22. Existing exports are in [continent-key-set-v1](C:/temp-new-content/map-keys/continent-key-set-v1), including:

- `continent-locations.csv`: `Continent,Key,Location,Notes,PixelX,PixelY`
- `overlay-verification.json`: source hashes, output paths, dimensions, transformed markers and unchanged-pixel verification
- Four `*-transparent-overlay.png` and four `*-keyed-4k.png` files

**Lore and geographic authority:**

- [Severed_Valleys_World_Plan_Draft.md](C:/temp-new-content/Severed_Valleys_World_Plan_Draft.md): un-ingested continent/biome/cultural proposals, H1–H7 hubs, T01–T15 terminals and S001–S140 small locations.
- [HYPOTHETICAL_REALM_ROAD_MAP.md](C:/Work/DungeonDraft/Maps/Regional/HYPOTHETICAL_REALM_ROAD_MAP.md): written Vael geography, elevations, roads and connectivity.
- [The_Vael_Continent_Map_Plan.md](C:/temp-new-content/continent-maps/Rejected/The_Vael_Continent_Map_Plan.md): continental planning and correction history.
- Canonical catalog: `C:\Work\Agro_Repos_General\Severed_Valleys_Lore_Catalog`
- Formal schemas: [common.schema.json](C:/Work/Agro_Repos_General/Severed_Valleys_Lore_Catalog/schemas/common.schema.json), [location.schema.json](C:/Work/Agro_Repos_General/Severed_Valleys_Lore_Catalog/schemas/location.schema.json), [map.schema.json](C:/Work/Agro_Repos_General/Severed_Valleys_Lore_Catalog/schemas/map.schema.json)

Catalog records use IDs, relationships, claims and provenance. Locations add `geography,population,story_links,maps,current_condition`; maps add `map_data`, including areas and `wireframe_ascii`. These schemas should be consulted directly before integrating catalog data.

## 3. Wireframe generation and assets

The geographic guides are generated with **PowerShell and `System.Drawing`**.

| Renderer | Outputs and dimensions |
|---|---|
| [render-wireframes.ps1](C:/temp-new-content/world-wireframes/render-wireframes.ps1) | Hardcoded original world/continent geometry. `C:\temp-new-content\world-wireframes\01-world.png` through `10-airship-routes.png`: **1600×1100 RGBA**. Includes separate continent location and terrain sheets. |
| [render-current-world-layout.ps1](C:/temp-new-content/world-maps/render-current-world-layout.ps1) | Reads world JSON; `World_Map_Generation_Wireframe.png` and `World_Map_Reference_Chart.png`: **1800×1200 RGBA**. |
| [render-continent-layout.ps1](C:/temp-new-content/continent-maps/Rejected/render-continent-layout.ps1) | Vael annotated layout: **2000×1400**; generation wireframe: **1800×1200**. |
| [render-other-continent-guides.ps1](C:/temp-new-content/continent-maps/Rejected/render-other-continent-guides.ps1) | `avarra-generation-wireframe.png`, `serevain-generation-wireframe.png`, `nacre-generation-wireframe.png` under `Rejected`: **1800×1200 RGBA**. |
| [draw-talon-try-1-wireframe.ps1](C:/temp-new-content/continent-maps/Rejected/draw-talon-try-1-wireframe.ps1) | Local correction guide **1100×860**; accompanying `talon-try-1-mask.png` is **5056×3392**, black/white. |

**Coordinate transforms differ:** world rendering adds `(100,50)`; Vael generation uses `x=200+14x`, `y=100+12y`; other continents use a uniform fitted scale centered in the output. There is no universal GIS coordinate system.

**Symbols/colors:** coast polygons, gray ridge lines, blue rivers, brown dashed Vael roads, small site dots and hub squares. Common colors include blue-gray ocean, beige land, green forest, teal wetland, tan upland, gray mountains and near-white snow. Serevain's lavender regions represent **underground habitation**, not blight. There is **no shared palette file**.

**Current selected maps**, all **5056×3392 RGB**, with **1600×1073 JPG previews**, reside in `C:\temp-new-content\continent-maps\Chosen`:

- [the-vael-full-resolution-v1.png](C:/temp-new-content/continent-maps/Chosen/the-vael-full-resolution-v1.png)
- [serevain-full-resolution-v1-clean.png](C:/temp-new-content/continent-maps/Chosen/serevain-full-resolution-v1-clean.png)
- [nacre-crown-closer-v2-terrain.png](C:/temp-new-content/continent-maps/Chosen/nacre-crown-closer-v2-terrain.png)
- [avarra-from-scratch-v3.png](C:/temp-new-content/continent-maps/Chosen/avarra-from-scratch-v3.png)

The latest style sample is now at [Style-Tests-2\the-vael-sample.png](C:/temp-new-content/continent-maps/Style-Tests-2/the-vael-sample.png). The earlier Downloads path was absent during discovery.

**Integration issues the app must account for:**

- Relocated renderers, production wrappers and overlay code still hardcode the old `continent-maps` root.
- Marker records reference older masters now in `Rejected`; existing overlays must not automatically be applied to selected maps.
- `Rejected` contains essential geometry/scripts as well as rejected artwork.
- Some draft lore still describes superseded Avarra southeast islands. The required replacement is connected coastal hills.
- Vael geography comes from written designs and existing battlemaps; generated artwork does not override them.
- The app should preserve clean masters, separate overlays and versioned outputs.

## 4. Local runtime and instructions

| Component | Verified value |
|---|---|
| Python executable | `C:\Users\Internet Outreach\AppData\Local\Programs\Python\Python312\python.exe` |
| Python version | **3.12.10, 64-bit**; launcher lists only this installation |
| Pillow | **13.0.0** |
| requests / httpx / urllib3 | **2.34.2 / 0.28.1 / 2.8.0** |
| google-auth / google-genai / google-cloud-aiplatform | **Not installed in this interpreter**; current caller does not require them |
| gcloud CLI | **590.0.0**; active configuration `default`, project `agro-5noh` |
| Application Default Credentials | File exists, but current caller obtains its token through `gcloud` instead |
| App dependencies/environment | None present in the empty `../Map-App` directory at discovery time |

**Relevant instruction files:**

- [C:\temp-new-content\AGENTS.md](C:/temp-new-content/AGENTS.md)
- [Chosen\AGENTS.md](C:/temp-new-content/continent-maps/Chosen/AGENTS.md)
- [Rejected\MAP_GENERATION_WORKFLOW.md](C:/temp-new-content/continent-maps/Rejected/MAP_GENERATION_WORKFLOW.md)
- [Vertex handoff guide](C:/Work/DungeonDraft/Asset_Storage/Vael/ANTIGRAVITY-GEMINI-VERTEX-HANDOFF.md)
- [Regional prompt guide](C:/Work/DungeonDraft/Maps/Regional/REGIONAL_MAP_PROMPT_GUIDE.md)
- [DungeonDraft AGENTS.md](C:/Work/DungeonDraft/AGENTS.md), [Maps AGENTS.md](C:/Work/DungeonDraft/Maps/AGENTS.md), [WS AGENTS.md](C:/Work/DungeonDraft/Maps/WS/AGENTS.md)
- [Lore Catalog AGENTS.md](C:/Work/Agro_Repos_General/Severed_Valleys_Lore_Catalog/AGENTS.md)

Some instructions contain outdated paths or superseded artistic decisions. **Latest owner directions take precedence**, including the corrected style sample, automatic rate-limit retries, preserving versions and no Lore Catalog ingestion without authorization.
