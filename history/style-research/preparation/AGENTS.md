# Controlled map-style experiments

The owner's current instruction is to prepare actionable controlled tests. This experiment-specific design supersedes inherited automatic improvement passes, changing image references, and retry-until-it-looks-right workflows.

- Use the exact existing Serevain wireframe; do not simplify, redraw, crop or replace it.
- Preparation creates documents, prompts and a matrix only. No image/API requests during preparation.
- Single-term and combination tests use only the wireframe as image input. Chosen Serevain is the visual comparison target, not a supplied style image.
- Keep the baseline, image bytes, request settings and all untested instructions identical. No hidden stylistic reference captions or conversation context.
- Include negative style terms, vague quality cues and material/genre terms as explicitly labeled hypotheses. Do not assume synonyms behave the same.
- Run only the numbered conditions in the plan when generation is subsequently requested. No automatic image repairs, extra improvement passes or unplanned retries. Preserve mismatches as experimental results.
- Run the fixed improvement/control pairs only in their designated stage, from the exact same parent image bytes.
- Never alter Chosen, Rejected, lore, world layouts or map-key metadata as part of a style test.
- Record exact request text, image hashes, settings, returned dimensions, failures and observations. No fabricated scores or conclusions.
- Keep user-facing updates short. Report the stage count and specific uncertainty rather than narrating each request.
