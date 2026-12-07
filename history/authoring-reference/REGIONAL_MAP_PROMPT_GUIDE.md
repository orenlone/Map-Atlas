# Regional Map Prompt Architecture & Authoring Checklist

## 1. What Our Prompts Contain That Produces the Regional Map Style

Reference map: [Sector 7 - v3 - w text.png](file:///C:/Work/Agro_Repos_General/Agro_Graphics_WS/5NOH%20Image%20Dump/Art%20Chosen/Sector%20(Regional)%20Maps/Sector%207%20-%20v3%20-%20w%20text.png)

Our regional map prompts work because they combine a **4-part structural architecture** with strict spatial and scaling rules:

### A. The Dot-Matrix ASCII Spatial Wireframe
1. **Dot-Matrix Padding (`.......`):** Because the IDE collapses consecutive spaces into a single space, every structural gap in the ASCII diagram is padded with periods (`.`). This preserves the 2D visual grid so the image generator reads the wireframe as a literal spatial layout.
2. **Explicit Quadrant Segregation (`NORTH`, `WEST`, `EAST`, `CENTER`, `SOUTHWEST`, `SOUTHEAST`, `CENTRAL SOUTH`):** Instead of dumping multiple locations into a single "South" bucket, splitting the lower half into `SOUTHWEST` (*Fallow Family Farmstead*, *Reed Family Cattle Grounds*, plowed fields), `SOUTHEAST` (*Miller's Watermill*, *Mud-market Trading tents*), and `CENTRAL SOUTH` (*Oakhaven*) forces the generator to place each cluster in its exact corner on opposite sides of the river.
3. **Embedded Micro-Wireframes:** For landmarks that have matching tactical battlemaps (such as *Thorne's Folly*), a miniature directional diagram is embedded inside its quadrant (`[Pavilion]─[Lodge]─[Silo]` over `[Smokehouse]...[Barn]`, `Pointing SE`) alongside the instruction `Tiny diminutive cluster`, so the tiny regional icon matches the battlemap's building layout.
4. **Named Negative Space:** Naming the massive central expanse (such as `[THE IRONWOOD WATCH]`) gives the generator a labeled geographical feature to fill the center of the map with continuous terrain rather than cramming landmarks together.

### B. The 3-Row Architectural Correction Matrix (`┌───┬───┐`)
Kept strictly to **3 high-impact rows** (adding extra negative rows shifts token weights and breaks the layout):
1. **Realistic Scale & Negative Space:** Commands the generator to shrink all building and town footprints (`tiny speck`, `vast 30-mile valley, not a crowded theme park`) and surround them with miles of continuous terrain and negative space.
2. **Landmark Anti-Trope Lock (Row 2):** Explicitly forbids the AI's default architectural clichés (e.g., `NOT a giant Victorian mansion` for *Thorne's Folly*, `NOT a Dracula/Ravenloft vampire castle with turrets and spires` for *The Sanguine Reliquary*, `NOT a modern suspension bridge` for *Chasm of the Silver Stag*).
3. **Landmark / Feature Definition (Row 3):** Defines the second high-risk landmark or structural feature positively so the AI renders the exact intended architecture rather than a generic fantasy trope.

### C. The "Grand Sweeping Perspective" Prose Formula & Keyword Isolation
1. **Artist & Style Lock:** Always opens with:
   > `A masterwork regional fantasy campaign map of [Region], hand-painted in the official D&D 5e / Pathfinder cartography style of Mike Schley and Jared Blando.`
2. **The Three-Part Sweeping Perspective Trigger:**
   - **Camera Angle:** `viewed from an illustrative high-overhead pictorial angle` (creates the ~60° bird's-eye tilt rather than a flat top-down schematic).
   - **Horizon Trigger (North Edge):** States at the northern boundary that the road/terrain `disappears into miles of [distant terrain]` (forces a vanishing point and receding distance at the top of the frame).
   - **Anti-Clutter Scale Clause:** `Scale is paramount: buildings and towns are tiny, dwarfed by miles of realistic, rolling geography, braided river networks, and massive negative space.`
3. **Strict Keyword Isolation:** Defining visual nouns (such as `wooden waterwheel`) must appear **only** inside the specific quadrant where they belong (`IN THE SOUTHEAST` under *Miller's watermill*). Mentioning a keyword anywhere else—even negatively (`no waterwheel here`)—causes the generator to draw the object in the wrong quadrant.

### D. Natural Color Palette, Perimeter & Cartographic Furniture
- **Color Palette via Style, Scene Accuracy & Artistic Vibe (No Artificial Sector Color Locks):** Do **not** assign artificial color palettes to sectors or inject restrictive "muted/slate-grey" color locks that drain the life out of the image and make maps look dead or monochrome. Let rich, natural colors emerge from the Mike Schley / Jared Blando D&D & Pathfinder cartography style, accurate material depiction of the scene, and the overall artistic vibe.
- **Perimeter & Frame:** Outer borders framed appropriately (e.g., rolling mist of *The Shroud* where applicable), rendered in `rich hand-drawn pictorial relief with delicate ink linework and warm watercolor parchment washes. Ornate brass border, antique compass rose, scale bar, and an elegant banner inscribed: 'Regional Map of [Name]'.`
- **Negative Tail & Parameters:** `No modern castle spires, no suspension bridges, no Victorian mansions, no pie charts, no radial divisions, no floorplans, no computer UI, no battle grid. --ar 3:4 --style raw --v 6.1`

---

## 2. Checklist: What Is Needed to Write a New Regional Map Prompt

To draft a regional map prompt in this style, provide (or direct me to pull from the Lore Catalog / adventure docs):

1. **Region Identity & Banner Text:**
   - Which region, road corridor, or sub-region are we mapping, and what exact title should be inscribed on the top scroll banner (e.g., `'Regional Map of ...'`)?
2. **Primary Biome & Central Negative-Space Feature:**
   - What is the dominant geography covering the miles of open space (e.g., dense pine basin, terraced alpine crags and meadows, blighted no-man's-land, coastal cliffs)?
   - What **named expanse** should sit in the center of the wireframe (like *The Ironwood Watch*) so the AI labels the open terrain instead of filling it with buildings?
3. **The Northern Horizon Trigger:**
   - What sits at the **North edge** receding into the distance to trigger the tilted panoramic horizon (e.g., a highway disappearing into rolling pines, towering alpine crags, a high mountain pass)?
4. **Landmarks by Quadrant (`NORTH`, `WEST`, `EAST`, `CENTER`, `SOUTHWEST`, `SOUTHEAST`, `SOUTH`):**
   - Which specific named POIs go into which quadrant?
   - How are they linked by roads, switchbacks, rivers, bridges, or gorges?
5. **Battlemap Micro-Wireframes (If Applicable):**
   - Do any of the landmarks already have tactical battlemaps (or composite road/dungeon layouts) whose building arrangement or road geometry needs a **micro-wireframe** inside its quadrant so the regional map matches the tactical maps?
6. **Top 2 Architectural Anti-Tropes (For the 3-Row Correction Matrix):**
   - Row 1 is always **Realistic Scale & Negative Space**. Which **two specific landmarks or architectural features** get Rows 2 and 3 to block AI clichés (e.g., "NOT a medieval castle with spires—it is a cliff-carved elven citadel", "NOT a gentle bridge—it is a fortified stone curtain wall and gatehouse")?
7. **Scene Vibe & Lighting (Without Sector Color Assignments):**
   - What is the natural time of day, weather, and artistic vibe of the scene so the generator can render vibrant, accurate, living colors suited to the terrain and style without monochrome color restrictions?

---

## 3. Validated Vertex AI (`gemini-3.1-flash-image`) Regional Map Execution Formula

When rendering regional maps directly through the Vertex AI endpoint via [`vertex_generate.py`](file:///C:/Work/DungeonDraft/Maps/WS/scripts/vertex_generate.py), combining the **Dot-Matrix ASCII Wireframe + 3-Tier Architectural Matrix** with **3 Multi-Reference Images** produces immediate 4K results with vibrant, living color:

1. **Reference 1 — Regional Style, Frame & Callout Label Master:**
   - [`Sector 7 - v3 - w text.png`](file:///C:/Work/Agro_Repos_General/Agro_Graphics_WS/5NOH%20Image%20Dump/Art%20Chosen/Sector%20(Regional)%20Maps/Sector%207%20-%20v3%20-%20w%20text.png)
   - *Role:* Locks the High-Angle Grand Sweeping Perspective, hand-inked linework, ornate oak-leaf and acorn parchment frame, unfurled top ribbon banner, and dark-outlined cream serif callout labels.
2. **Reference 2 — High-Mountain & Gorge Regional Style Master:**
   - [`Sector 7-north - v1 - w text.png`](file:///C:/Work/Agro_Repos_General/Agro_Graphics_WS/5NOH%20Image%20Dump/Art%20Chosen/Sector%20(Regional)%20Maps/Sector%207-north%20-%20v1%20-%20w%20text.png)
   - *Role:* Locks how sheer mountain crags, switchback passes, deep chasms, and cliff-carved monuments are drawn in the regional style.
3. **Reference 3 — Vibrant Living Color Palette & Battlemap Corridor Master:**
   - [`Set-1D-K--Set-2-Final-b--SMALL.png`](file:///C:/Work/DungeonDraft/Maps/WS/Set-1D-K--Set-2-Final-b--SMALL.png) (or the relevant battlemap composite for the region)
   - *Role:* Injects rich, saturated, natural tabletop colors (warm cream limestone, sunlit golden/orange/pink blossoms, emerald pine greens, warm golden-tan roads, and deep contrast) so the regional map is vibrant and alive rather than muted or monochrome.

### Example CLI Invocation (`2:3` Portrait or `3:2` Landscape at 4K)
```powershell
py -B "C:\Work\DungeonDraft\Maps\WS\scripts\vertex_generate.py" `
    --prompt-file "C:\Work\DungeonDraft\Maps\Regional\prompts\sector1_alpine_harrowed_road_map_prompt.txt" `
    --ref "C:\Work\Agro_Repos_General\Agro_Graphics_WS\5NOH Image Dump\Art Chosen\Sector (Regional) Maps\Sector 7 - v3 - w text.png" "Regional Map Art Style, Ornate Oak-Leaf Frame, Top Parchment Banner and Callout Label Reference" `
    --ref "C:\Work\Agro_Repos_General\Agro_Graphics_WS\5NOH Image Dump\Art Chosen\Sector (Regional) Maps\Sector 7-north - v1 - w text.png" "High-Mountain Cliff, Gorge and Switchback Regional Map Reference" `
    --ref "C:\Work\DungeonDraft\Maps\WS\Set-1D-K--Set-2-Final-b--SMALL.png" "Vibrant Living Color Palette Master and Source Road Atlas" `
    --aspect-ratio "2:3" `
    --output "C:\Work\DungeonDraft\Maps\Regional\Regional_Map_Harrowed_Road_4K.png" `
    --preview-dir "C:\Users\Internet Outreach\.gemini\antigravity\brain\<CONVERSATION_ID>"
```
