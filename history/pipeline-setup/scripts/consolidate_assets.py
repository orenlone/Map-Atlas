"""Copy the explicitly approved inputs and record SHA-256 provenance.

No network operations. Source files are read only. Runtime renderers use the
consolidated copies, not the original source directories.
"""

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import shutil


ROOT = Path(__file__).resolve().parents[1]
INVENTORY = ROOT / "config" / "consolidated_inventory.json"
ASSETS = [
    (r"C:\temp-new-content\continent-maps\Style-Tests-2\the-vael-sample.png", "style_anchor/the-vael-sample.png"),
    (r"C:\temp-new-content\world-maps\World_Map_Layout.json", "geography/layouts/World_Map_Layout.json"),
    (r"C:\temp-new-content\continent-maps\Rejected\The_Vael_Continent_Layout.json", "geography/layouts/The_Vael_Continent_Layout.json"),
    (r"C:\temp-new-content\continent-maps\Rejected\Other_Continents_Layout.json", "geography/layouts/Other_Continents_Layout.json"),
    (r"C:\temp-new-content\continent-maps\Rejected\Closer_Continent_Inputs.json", "geography/layouts/Closer_Continent_Inputs.json"),
    (r"C:\temp-new-content\continent-maps\Rejected\Full_Resolution_Map_Set_v1.json", "geography/layouts/Full_Resolution_Map_Set_v1.json"),
    (r"C:\temp-new-content\map-keys\Continent_Key_Markers.json", "geography/markers/Continent_Key_Markers.json"),
    (r"C:\temp-new-content\map-keys\Regional_Reference_Markers.json", "geography/markers/Regional_Reference_Markers.json"),
    (r"C:\temp-new-content\world-maps\World_Map_Generation_Wireframe.png", "geography/wireframes/World_Map_Generation_Wireframe.png"),
    (r"C:\temp-new-content\world-maps\World_Map_Reference_Chart.png", "geography/wireframes/World_Map_Reference_Chart.png"),
    (r"C:\temp-new-content\continent-maps\Rejected\avarra-generation-wireframe.png", "geography/wireframes/avarra-generation-wireframe.png"),
    (r"C:\temp-new-content\continent-maps\Rejected\serevain-generation-wireframe.png", "geography/wireframes/serevain-generation-wireframe.png"),
    (r"C:\temp-new-content\continent-maps\Rejected\nacre-generation-wireframe.png", "geography/wireframes/nacre-generation-wireframe.png"),
    (r"C:\temp-new-content\continent-maps\Rejected\The_Vael_Continent_Generation_Wireframe.png", "geography/wireframes/vael-generation-wireframe.png"),
    (r"C:\temp-new-content\world-wireframes\render-wireframes.ps1", "geography/renderers/render-wireframes.ps1"),
    (r"C:\temp-new-content\world-maps\render-current-world-layout.ps1", "geography/renderers/render-current-world-layout.ps1"),
    (r"C:\temp-new-content\continent-maps\Rejected\render-continent-layout.ps1", "geography/renderers/render-continent-layout.ps1"),
    (r"C:\temp-new-content\continent-maps\Rejected\render-other-continent-guides.ps1", "geography/renderers/render-other-continent-guides.ps1"),
    (r"C:\temp-new-content\continent-maps\Rejected\draw-talon-try-1-wireframe.ps1", "geography/renderers/draw-talon-try-1-wireframe.ps1"),
]


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def save_inventory(data):
    INVENTORY.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def copy_assets():
    if INVENTORY.exists():
        raise FileExistsError("Inventory already exists; use --finalize to verify adapted copies.")
    # Preflight every input and collision before copying any file.
    prepared = []
    for original, relative in ASSETS:
        source = Path(original)
        destination = ROOT / relative
        source_hash = sha256(source)
        if destination.exists() and sha256(destination) != source_hash:
            raise FileExistsError(f"Refusing to overwrite a different existing file: {destination}")
        prepared.append((source, destination, source_hash))
    records = []
    for source, destination, source_hash in prepared:
        destination.parent.mkdir(parents=True, exist_ok=True)
        if not destination.exists():
            shutil.copy2(source, destination)
        copied_hash = sha256(destination)
        if copied_hash != source_hash:
            raise RuntimeError(f"Copy hash mismatch: {destination}")
        records.append({
            "original_path": str(source), "new_path": str(destination),
            "relative_path": destination.relative_to(ROOT).as_posix(),
            "byte_size": destination.stat().st_size, "sha256": copied_hash,
            "original_byte_size": source.stat().st_size,
            "original_sha256": source_hash, "copy_sha256": copied_hash,
            "copy_verified": True, "modified_after_copy": False,
            "original_unchanged": True,
        })
    data = {
        "schema_version": 1, "workspace_root": str(ROOT),
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "hash_algorithm": "SHA-256", "asset_count": len(records),
        "vertex_image_requests_during_setup": 0,
        "hash_semantics": "sha256/byte_size describe the current consolidated file; original_sha256/original_byte_size describe the unchanged source; copy_sha256 records the verified byte-identical copy before renderer adaptation.",
        "files": records,
    }
    save_inventory(data)
    print(json.dumps({"copied_and_verified": len(records), "inventory": str(INVENTORY)}))


def finalize():
    data = json.loads(INVENTORY.read_text(encoding="utf-8"))
    for record in data["files"]:
        source = Path(record["original_path"])
        destination = Path(record["new_path"])
        if sha256(source) != record["original_sha256"] or source.stat().st_size != record["original_byte_size"]:
            raise RuntimeError(f"Original source changed during setup: {source}")
        current_hash = sha256(destination)
        modified = current_hash != record["copy_sha256"]
        if modified and destination.suffix.lower() != ".ps1":
            raise RuntimeError(f"Unexpected modification of copied asset: {destination}")
        record.update(sha256=current_hash, byte_size=destination.stat().st_size,
                      modified_after_copy=modified, original_unchanged=True)
        if modified:
            record["adaptation"] = "Local layout/output paths, optional output directory, and safe version-preserving render behavior; no geographic redesign."
    data["verified_at_utc"] = datetime.now(timezone.utc).isoformat()
    save_inventory(data)
    print(json.dumps({"verified_originals": len(data["files"]),
                      "adapted_renderers": sum(r["modified_after_copy"] for r in data["files"])}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--finalize", action="store_true")
    args = parser.parse_args()
    finalize() if args.finalize else copy_assets()
