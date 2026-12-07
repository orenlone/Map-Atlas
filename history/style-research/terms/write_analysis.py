"""Turn observed ratings into a comparison ledger; never infers causality from one image."""
from pathlib import Path
import csv
import json

root = Path(__file__).resolve().parent

def rebuild():
    notes = {}
    for path in sorted(root.glob('observations*.json')):
        notes.update(json.loads(path.read_text(encoding='utf-8')))
    terms = {t['id']: t['test_text'] for t in json.loads((root/'terms.json').read_text(encoding='utf-8'))['factors']}
    axes = [('linework_0_4','Linework'),('modeled_shading_0_4','Shading'),('photo_texture_0_4','Photo texture')]
    controls = [notes[key] for key in ['C00A','C00B']]
    ranges = {key:(min(n[key] for n in controls),max(n[key] for n in controls)) for key,_ in axes}
    target = json.loads((root/'target_profile.json').read_text(encoding='utf-8')) if (root/'target_profile.json').exists() else {}
    text = '''# Live analysis — map style terms

## What the experiment must decide

1. **Observed association:** what changed in this sample relative to BOTH identical-prompt controls? Compare mountains, forests, rock and water separately, including palette/exposure and within-map consistency. Do not credit a word for defects already present in the controls.
2. **Repeatability:** does an independently generated repeat of the exact condition move the same traits in the same direction? A single attractive result is not confirmation. Opposite or control-range results leave the effect uncertain. Two consistent samples provide limited directional support, not a universal guarantee.
3. **Target usefulness:** does the repeated treatment match the chosen Serevain's painted relief, selective integrated contours, textured tree crowns and varied color? A controllable effect can still point away from the target.
4. **Content cost:** separate style changes from moved geography, changed materials, added features and inflated site symbols. A keyword may be informative diagnostically while unsuitable for production.
5. **Combination behavior:** compare each group with its constituent singles AND controls. Record which traits survive, disappear or change. Judge the exact group as a tested unit; do not assume additive effects or attribute a broad group's change to a particular pair without a pair test.
6. **Adoption:** promote a wording/group only after repeat review supports the intended rendering and geographic/site fidelity is acceptable. Then test the identical style block on other correctly validated map layouts. A 1K finding still needs a production-resolution check before claiming it applies at 4K.

Assistant-assigned 0–4 ratings below are descriptive ordinal judgments, not instrument measurements, p-values or a composite style score. Palette, exposure, local rendering differences and visible evidence remain essential. No term is confirmed or adopted merely because its score lies outside the two controls.

## Fixed target and control comparison

'''
    text += target.get('fixed_target_description','Target reference review pending.')+'\n\n'
    text += '| Trait | Observed control range | Chosen Serevain target |\n| --- | --- | --- |\n'
    for key,label in axes:
        lo,hi=ranges[key]
        text += f'| {label} | {lo}–{hi} | {target.get(key,"pending")} |\n'
    text += '''
The two controls already vary in ocean appearance and relief. Repeated purple surface-cavern/rectangular guide artifacts occur without the style terms; their presence alone is not evidence that a particular word caused them. New coastline, lake, zoom or ridge changes are logged separately.

## Current comparison ledger

All single-term findings remain provisional until their repeat and qualitative review. “Outside range” describes only these scored dimensions and these controls; it does not prove an effect. Color/exposure findings can be important even when the three scores overlap.

| ID / image | Term | Line / shade / photo | Compared with control range | Layout | Observed evidence |
| --- | --- | --- | --- | --- | --- |
'''
    for identifier in sorted(k for k in notes if k.startswith(('S','R','G','I')) or k=='ALL'):
        note=notes[identifier]
        if not isinstance(note,dict): continue
        changes=[]
        for key,label in axes:
            value=note.get(key)
            if value is None: continue
            lo,hi=ranges[key]
            if value<lo: changes.append(label+' below')
            elif value>hi: changes.append(label+' above')
        contrast=', '.join(changes) or 'Scored axes overlap; inspect qualitative notes'
        scores='/'.join(str(note.get(key,'?')) for key,_ in axes)
        name=terms.get(identifier,note.get('condition_label',identifier))
        evidence=note.get('note','').replace('|','\\|').replace('\n',' ')
        image=(root/'trials'/(identifier+'.png')).as_posix()
        text += f'| [{identifier}]({image}) | {name} | {scores} | {contrast} | {note.get("geography_pass_fail","not assessed")} | {evidence} |\n'
    if (root/'repeat_findings.json').exists():
        text += '''
## Observed repeat findings

An independent image-only review used anonymous filenames without knowing the words. Within that review, both ink samples were rated **4/1/0** (linework/shading/photo). The high-angle samples differed: **1/4/4** initially and **3/3/1** on repeat. Its controls were linework2, shading3–4 and photo1–2. Do not mix this reviewer's numerical scale with the primary reviewer's control scale.

- **Subtle fine ink:** the two identical submitted requests both produced dominant linework and flatter shaded relief. This supports a two-sample direction in this setup, not a universal law. It overshoots the target's selective linework and is not adopted as a standalone style.
- **High-angle:** the initially photographic appearance did not reproduce. The experiment does not support treating this as a reliable photorealism switch.
- Request and input SHA-256 hashes were verified identical within each repeat pair. Both results retain geographic problems and are not production maps.

[Detailed repeat evidence](repeat_findings.json)
'''
    text += '''
## Preregistered diagnostic confirmations

- **R01 repeats S03, “subtle fine ink.”** Initial linework rating 4 versus both controls at 1. Test whether stronger integrated drawing repeats, and whether flatter shading is an accompanying trade-off.
- **R02 repeats S04, “high-angle.”** Initial photographic-texture rating 4 versus both controls at 1. Test whether that photographic direction repeats, rather than treating the phrase as a harmless camera instruction.
- These repeats establish behavior, not production approval. Both original samples have geographic problems. Group confirmation choices remain open until group outputs have been reviewed.

## Rules for conclusions

| Evidence | Permitted conclusion / next action |
| --- | --- |
| One visible difference | Candidate association; no causal/repeatability claim. |
| Repeat shows the same qualitative direction beyond observed control variation | Limited directional support under this exact prompt, input and model setup. Evaluate target fit separately. |
| Repeat reverses, overlaps ordinary control variation or cannot be compared | Effect not established; keep it out of a claimed reliable recipe. |
| Useful repeated style but added/moved content | Diagnostic finding only; do not adopt it as a finished map solution. |
| A tested group works but individual contributions are unresolved | Reuse only that exact tested group if confirmed; do not claim its words are interchangeable or independently sufficient. |
| Same recipe works only on Serevain | Map-specific result; cross-map repeatability not yet established. |

This ledger will be revised from actual images and repeat results. There is currently no confirmed final style recipe. See [the live clickable image index](INDEX.md) and [ratings](scorecard.csv).
'''
    (root/'ANALYSIS.md').write_text(text,encoding='utf-8')
    path=root/'scorecard.csv'
    with path.open(encoding='utf-8-sig',newline='') as f:
        reader=csv.DictReader(f); fields=list(reader.fieldnames); rows=list(reader)
    if 'target_relation' not in fields: fields.append('target_relation')
    for row in rows:
        note=notes.get(row['id'])
        if not isinstance(note,dict): continue
        for key in fields:
            if key in note: row[key]=note[key]
        row['observed_difference_from_control']=note.get('note','')
        row['reviewer_notes']=note.get('review_limit',row.get('reviewer_notes',''))
    temporary=path.with_suffix('.tmp')
    with temporary.open('w',newline='',encoding='utf-8-sig') as f:
        writer=csv.DictWriter(f,fieldnames=fields); writer.writeheader(); writer.writerows(rows)
    temporary.replace(path)
    return len(notes)

if __name__=='__main__': print(json.dumps({'reviewed_records':rebuild(),'analysis':str(root/'ANALYSIS.md')}))
