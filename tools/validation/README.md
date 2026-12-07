# Stored Atlas layout validation

This is a local, validation-only copy of the version-1 contract used by the four stored Atlas layouts. It is not the LIVE geography-input contract and does not define an app workflow. LIVE requests use the app's current geography schema and phase APIs.

Original read-only files from `real/Map-App`, copied on 4 December 2026:

| File | Original SHA-256 |
|---|---|
| `scripts/map_contract.py` | `944e9c7cd8c4b2b4c2d8f354d4f3dd9786e0a1df715022c93ab2d63f068b2611` |
| `config/map_job.schema.json` | `299bc99353b644a2ee2d1d34816edf2420076e6b58a180ad69387b6118f6defd` |

The schema is unchanged. The Python copy locates that schema beside itself and recognizes multiple shared endpoints where two river channels split and rejoin around an island. This correction was also found in the later prototype. Each interior intersection still requires an explicit crossing meaning; overlapping lines remain invalid. No river, island or road geometry was changed to satisfy the validator.

The installed Atlas validator imports this local copy, so it no longer depends on `real`, `hacked`, an old `Map-App` folder or a `PYTHONPATH` override. Python dependencies are `jsonschema` and `shapely`, already included in LIVE's requirements. Run from Map-Atlas with `../LIVE/.venv/Scripts/python.exe -B tools/validate_atlas.py`.
