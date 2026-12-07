# Rate-limit handling amendment

The owner explicitly instructed automatic retries for Vertex rate limits. HTTP 429 rejections are logged, followed by 30-60 second backoff and an identical request. They are not counted as new image conditions. This supersedes the earlier no-retry rule. Prompt/content/setting changes remain prohibited during a condition.

# Current execution amendment

The owner authorized the initial screen at 1K in `C:\temp-new-content\prompt-term-test`. This supersedes the copied 4K preparation setting. All fresh generation and editing arms use 1K, the unchanged original wireframe, and proportionally scaled site marks. `INDEX.md` is the live clickable result list.

# Serevain map-style experiment — 1K execution — ready-to-review specification

Status: preparation only. **No Vertex/image request has been made by this package.** The owner's current request is to make the plan actionable. Existing maps, lore, geometry and map keys are preserved.

## 1. Fixed inputs and settings

- Exact existing wireframe: `C:\temp-new-content\continent-maps\Rejected\serevain-generation-wireframe.png` (1800 × 1200). The copy in `inputs/` has identical bytes/hash. No redraw, crop, neutralization or simplification.
- Comparison target: `C:\temp-new-content\continent-maps\Chosen\serevain-full-resolution-v1-clean.png`. It is inspected beside results and is **not** an input to the word tests.
- Only image input to initial generation conditions: that one wireframe PNG, supplied at its existing native size without recompression.
- Existing Vertex model/endpoint and request settings: `request_settings.json`; native landscape 1K, 3:2, expected 1264 × 848. Fresh request per trial, no conversation history, no style-image references, no hidden descriptive captions. Temperature/top-p/seed remain consistently unspecified, as in the existing method; do not silently add unsupported controls.
- Geographic interpretation, locations, size limits and presentation requirements are in the exact common `baseline.prompt.txt`. None changes between word conditions.

## 1a. First runnable action

The no-network preflight command is:

```powershell
py -B "C:\temp-new-content\prompt-term-test\run_trials.py" --ids C00A C00B --dry-run
```

It validates the locked input bytes, exact registered prompts and settings, and makes zero image requests. This preflight has been run during preparation. When image generation is subsequently requested, the first actual batch is exactly two controls:

```powershell
py -B "C:\temp-new-content\prompt-term-test\run_trials.py" --ids C00A C00B --execute
```

Review those two outputs before the single-term screen. Later batches use the exact IDs already in `render_matrix.csv`: S01–S43; then G01–G05 and ALL; then I00A, I00B, I01A, I01B. `--execute` is an explicit network/cost switch; no paid execution is part of preparing this plan. The default without that switch is also a dry run.

## 2. Numbered execution sequence and budget

| Stage | Action | Image requests |
| --- | --- | ---: |
| 1 | C00A and C00B identical baselines; then S01–S43 individually | 45 |
| 2 | G01–G05 fixed combinations, then ALL | 6 |
| 3 | Two same-parent improvement/control pairs | 4 |
| Initial screen total | No automatic extra passes or repairs | **55** |
| 4 | Confirm two shortlisted terms, two shortlisted groups, and repeat all four improvement arms | 8 |
| 5 | Validate confirmed style on Nacre, corrected Avarra, and validated Vael wireframes | 3 |
| Complete maximum as currently reserved | Includes conditional confirmation and cross-map validation | **66** |

These are deliberately staged counts, not a command to render the whole table now. Preparation is the only completed stage. Begin execution with C00A and C00B; inspect the control's geographic legibility and record its ordinary variation before single-term requests. If the common baseline must change, create a new experiment version and discard no existing results; do not change it midway through a comparison.

Stage 1 is a screen: one result per term is provisional, not proof of a repeatable effect. After the screen, evaluate the fixed groups, then ALL, then the improvement pairs. Review those outcomes before filling `confirmation_selection.json`. Stage 4 supplies the second observation for the shortlisted terms/groups and each improvement arm. Select the two terms and two groups closest to the liked Serevain rendering **among those that preserve geography and site scale**; ALL is eligible for a group slot. Its editing arms reuse one parent and do not establish repeatability of generating ALL. Record ties/uncertainty rather than manufacture a winner. If fewer qualify, leave unused slots unrun and report the lower actual count.

## 3. Exact baseline

```text
Create a continent map from the attached Serevain geographic wireframe.
Preserve its coastline, north-up orientation, relative proportions, framing, ridge axes, lake, waterways, region positions and marked location positions. Keep the complete landmass within the image with the wireframe's ocean margins.
Gray ridge lines indicate elevated terrain; blue lines indicate waterways; region blocks indicate geographic areas, not rectangular surface objects. The violet area denotes underground cavern country with living surface terrain. Dots and squares mark site positions, not labels.
The northwestern high ground contains the mountain lake and connected ridges. Western slopes contain forest. The eastern interior contains the existing dry/volcanic country and cultivated terrace regions. Maintain these regions and the drainage relationships in the wireframe. Do not introduce additional rivers, landmasses, settlements or agricultural areas.
Keep marked sites at their established positions and at continental scale: an entire settlement mark occupies at most 1-4 pixels at the requested output size. Preserve route connections without enlarging structures.
Return a landscape 3:2 image at native 1K, 1264 x 848, with no text, labels, numbers, frame, compass, North Star, north arrow, scale bar or inset.
```

Each single condition appends exactly its one listed phrase and a period. Group prompts append only their listed phrases, in ID order. ALL appends every listed term in ID order. Every fully resolved request prompt is already saved beside its planned output name in `trials/`; there is no opportunity for a runner to paraphrase it.

## 4. Single-term conditions

These are candidate clauses or short phrases, not statements about known effects. Some are compound source phrases; their result establishes only the effect of that phrase, not of every adjective within it. Original bundled descriptions are explicitly split where practical; `terms.json` preserves the exact source quotes and every normalization. Dimensional, three-dimensional relief and richly modeled are separate conditions: synonym equivalence is not assumed.

| ID | Exact appended test text |
| --- | --- |
| S01 | illustrated |
| S02 | painted |
| S03 | subtle fine ink |
| S04 | high-angle |
| S05 | sweeping |
| S06 | pictorial perspective |
| S07 | dimensional |
| S08 | three-dimensional relief |
| S09 | richly modeled |
| S10 | limestone |
| S11 | cream rock |
| S12 | warm |
| S13 | shaded rock |
| S14 | deep shadows |
| S15 | cool shadows |
| S16 | richly colored |
| S17 | restrained colors |
| S18 | fine natural forest texture |
| S19 | varied vegetation |
| S20 | subtle atmospheric depth |
| S21 | natural transitions |
| S22 | finely painted water |
| S23 | softly painted |
| S24 | blue-green ocean |
| S25 | modest coastal glow |
| S26 | not a flat diagram |
| S27 | not a coarse cartoon |
| S28 | refined |
| S29 | finished |
| S30 | craftsmanship |
| S31 | carefully |
| S32 | fine detail |
| S33 | fantasy |
| S34 | clear |
| S35 | beautiful |
| S36 | painterly |
| S37 | painterly depth |
| S38 | visually clean |
| S39 | Do not copy the wireframe's flat shapes |
| S40 | Do not copy the wireframe's straight polygon corners |
| S41 | Do not copy the wireframe's diagram appearance |
| S42 | calm water |
| S43 | natural shallows |

The material, sweeping/angle, genre and clarity cues can also change content or layout. They are included to expose that behavior, not automatically endorsed as production style instructions. All original instructions classified as fixed content, reference context or presentation are documented in `terms.json`. No claim is made that the exact original compound wording behaves identically to these decomposed clauses. If that wording comparison becomes necessary, preregister it as a separate condition rather than silently rewriting a group.

## 5. Fixed combinations and all-terms test

| ID | Group | Term IDs |
| --- | --- | --- |
| G01 | Medium and ink | S01, S02, S03 |
| G02 | View and relief | S04, S05, S06, S07, S08, S09 |
| G03 | Rock color and shading | S10, S11, S12, S13, S14, S15, S16, S17 |
| G04 | Forests and region edges | S02, S18, S19, S21 |
| G05 | Water and atmosphere | S20, S22, S23, S24, S25 |
| ALL | Every candidate, including negatives and quality cues | S01–S43 |

These groups test selected combinations; they do not establish all possible interactions. ALL is an experiment, **not a proposed final style prompt**. Contradictory or content-altering results are valid evidence and must be retained. Do not adjust the group membership after seeing its result without assigning a new condition ID and logging the extra call.

## 6. Exact “improve it” experiment

Use the original C00A output for both I00A/I00B. Use the original ALL output for both I01A/I01B. Parent PNG bytes must match within each pair; neither arm uses the other arm's output.

- A arms: the common edit prompt, without an improvement phrase.
- B arms: the exact same prompt plus the separate sentence **`Improve it.`**
- Both arms get the same single full-resolution parent PNG, the same request settings and the same preservation/presentation constraints. Original creation prompt/IDs/hashes stay in provenance; no extra reference image or unlogged prose is added.
- Compare parent → ordinary resubmission, parent → improvement, and ordinary resubmission → improvement. Record color, detail, added clutter/landmarks, geographic drift and any style shift. Do not assume improvement is harmful or beneficial.
- R05–R08 repeat those four arms from the **same original parent bytes**, not from their first edit outputs.

## 7. Review procedure

1. Inspect the entire frame for coastline, ridge/lake/drainage, biome positions, site positions, landmark scale, extra features and forbidden decorations. Use the wireframe/recorded geography as authority.
2. At the same zoom, compare the mountain, forest, rock and coast/ocean regions. `review_regions.json` defines inspection windows; lock them after checking the first control, before scoring terms. Record separate matched-feature windows for the chosen Serevain comparison target, whose framing differs; do not pretend pixel-wise alignment. Never geometrically realign experimental results to conceal moved geography.
3. Use neutral condition IDs when displaying the review images; consult the keyword legend after describing what changed. Compare controls to each other before attributing every difference to a term.
4. Fill `scorecard.csv` with observed differences; all fields are currently blank. Suggested descriptive anchors: linework 0 none → 4 dominant; modeled shading 0 flat → 4 strongly volumetric; photographic texture 0 absent → 4 photographic; Serevain match 0 unlike → 4 close. High numbers are not automatically better. Describe hue, forest treatment and material changes in words.
5. Grade geography and site scale separately as pass/fail/uncertain. A style match with wrong geography is not a production candidate. Preserve the failed image; do not initiate a repair request inside the experiment.
6. Record contradictory repeats as uncertain. Do not publish a standardized style guide from one attractive image or from a combination that has never repeated.

## 8. Execution safeguards and outputs

- The matrix in `conditions.json` and `render_matrix.csv` is the execution specification. IDs, full prompt texts, settings, image inputs and dependency parents are fixed before a request.
- Log the actual request, input hashes, output hash/dimensions, returned model identifier if available, elapsed time and error status beside each trial. Never log access tokens. Copy no rejected result into Chosen automatically.
- Execute sequentially. An API/auth/empty-output failure is logged and stops the batch; there is no automatic billed retry or alternate model. An aesthetically unsuccessful but valid image remains a completed experimental observation, not a reason for an unplanned retry.
- No automatic second pass. Only the numbered improvement arms perform that operation.
- The preparation code does not invoke an API. The existing Vertex runner has not been executed or modified. The included `run_trials.py` adapter consumes the saved prompts verbatim, preserves original PNG input bytes and defaults to a no-network dry run. It stops on errors or unresolved previous submissions and does not automatically retry.

## 9. Converting evidence to a standardized style

After confirmation, write a compact style block using only the tested wording and combinations supported by the results. Document observed behavior and limitations; do not assume that synonyms, reordered clauses or newly merged wording are equivalent.

Transfer validation uses each continent's own correct geographic wireframe with the same confirmed style block and request method. **Avarra requires its connected, walkable southeast correction first; its selected delta image is not approved geography. The Vael's layout must be validated from written scenes and pre-existing battlemaps, not copied from a generated painting.** Nacre keeps its established outline and wild terrain. Validate those inputs before V01–V03; the three reserved transfer calls cannot run from guessed geometry. Reuse all existing lore/location/key data.

Matching Serevain on one wireframe does not yet establish cross-map consistency. If transfer fails, record what changed and design a bounded follow-up experiment. Do not restart a cycle of unrecorded whole-map repairs.
