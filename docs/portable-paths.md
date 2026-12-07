# Current Atlas paths and validation

Keep `Map-Atlas` and `LIVE` as sibling folders. `config/atlas-config.json` points to `../LIVE`; LIVE's workspace configuration points back to `../Map-Atlas`. Internal JSON paths are relative to the Atlas root. Markdown links are relative to their document.

From Map-Atlas in PowerShell:

```powershell
& ../LIVE/.venv/Scripts/python.exe -I -B tools/validate_atlas.py
```

The validator uses the local `tools/validation` copy of the stored version-1 layout contract and its unchanged schema. It needs Python with `jsonschema` and `shapely`, which LIVE's environment already supplies. No `PYTHONPATH`, prototype folder, external Lore Catalog, image generation or network access is needed. This validation contract describes stored Atlas geometry; assembly AIs submit new geography through LIVE's current phase contracts instead.

Map assembly researches the copied local data, including `canonical_record` in existing entries, `sources/the-vael/regional-geography.md` and the reviewed source/ruling copies. Original source paths and unresolved external IDs are provenance, not instructions to look outside Map-Atlas. Unknown coordinates, source statuses and unverified identities remain explicit.

Older artwork/job paths identify historical prototype output. They do not designate active LIVE jobs or override geography. Source images stay in their existing storage; the Atlas does not need them at runtime. Old migration/reconciliation tools are developer history, not commands for an assembly AI to run.
