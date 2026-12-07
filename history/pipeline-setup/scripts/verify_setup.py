"""Offline verification of the consolidated map workspace; no API calls.

Use --render-smoke to run the five local PowerShell wireframe renderers in
fresh validation folders. Existing source artwork and copied inputs are not
overwritten. The validation report stays under outputs/manifests.
"""

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
import subprocess

from PIL import Image, ImageChops


ROOT = Path(__file__).resolve().parents[1]
REQUIRED_DIRECTORIES = [
    "config", "style_anchor", "geography/layouts", "geography/markers",
    "geography/wireframes", "geography/renderers", "scripts",
    "outputs/manifests", "outputs/masters", "outputs/previews", "outputs/keyed", "docs",
]
RENDERERS = [
    "render-wireframes.ps1", "render-current-world-layout.ps1",
    "render-continent-layout.ps1", "render-other-continent-guides.ps1",
    "draw-talon-try-1-wireframe.ps1",
]


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def inside_workspace(path):
    return Path(path).resolve().is_relative_to(ROOT)


def verify(render_smoke=False, verify_originals=False):
    for relative in REQUIRED_DIRECTORIES:
        assert (ROOT / relative).is_dir(), f"Missing directory: {relative}"
    inventory = load_json(ROOT / "config/consolidated_inventory.json")
    assert inventory["asset_count"] == len(inventory["files"]) == 19
    checked_images = []
    for item in inventory["files"]:
        path = Path(item["new_path"])
        assert inside_workspace(path), f"Consolidated file outside workspace: {path}"
        assert path.stat().st_size == item["byte_size"], f"Size mismatch: {path}"
        assert sha256(path) == item["sha256"], f"SHA-256 mismatch: {path}"
        assert item["copy_sha256"] == item["original_sha256"] and item["copy_verified"]
        if verify_originals:
            original = Path(item["original_path"])
            assert sha256(original) == item["original_sha256"], f"Original changed: {original}"
        if path.suffix.lower() == ".png":
            with Image.open(path) as image:
                size, mode = image.size, image.mode
                image.verify()
            if path.parent.name == "wireframes":
                assert size == (1800, 1200), f"Unexpected wireframe dimensions: {path}: {size}"
            checked_images.append({"path": str(path), "dimensions": list(size), "mode": mode})
    json_paths = sorted((ROOT / "config").glob("*.json"))
    json_paths += sorted((ROOT / "geography/layouts").glob("*.json"))
    json_paths += sorted((ROOT / "geography/markers").glob("*.json"))
    for path in json_paths:
        load_json(path)
    config = load_json(ROOT / "config/pipeline_config.json")
    assert Path(config["workspace_root"]).resolve() == ROOT
    assert Path(config["style_anchor_png"]).resolve() == ROOT / "style_anchor/the-vael-sample.png"
    assert config["gcp_project"] == "agro-5noh"
    assert config["gcp_location"] == "global"
    assert config["vertex_model"] == "gemini-3.1-flash-image"
    assert config["vertex_endpoint"] == "https://aiplatform.googleapis.com/v1/projects/agro-5noh/locations/global/publishers/google/models/gemini-3.1-flash-image:generateContent"
    assert config["ai_studio_compiler_url"] == "https://ais-pre-bwgbcauu6yc2yytrvhciub-601440732548.us-west2.run.app/api/compile"
    assert Path(config["python_executable"]).is_file()
    assert Path(config["gcloud_executable"]).is_file()
    assert config["default_generation_config"] == {
        "aspect_ratio": "3:2", "image_size": "4K",
        "expected_dimensions": [5056, 3392], "preview_dimensions": [1600, 1073],
        "timeout_seconds": 240, "max_429_retries": 4,
        "retry_backoff_seconds": [30, 45, 60, 90],
    }
    palette_path = ROOT / "config/wireframe_palettes.json"
    assert palette_path.is_file(), "Palette documentation is missing"
    for name in RENDERERS:
        text = (ROOT / "geography/renderers" / name).read_text(encoding="utf-8-sig")
        assert "C:\\temp-new-content" not in text and "C:\\Work\\" not in text, f"External source path in renderer: {name}"
    result = {
        "verified_at_utc": datetime.now(timezone.utc).isoformat(),
        "workspace_root": str(ROOT), "verified_assets": len(inventory["files"]),
        "verified_json_files": len(json_paths), "verified_images": checked_images,
        "original_sources_checked": verify_originals,
        "vertex_image_requests_during_verification": 0,
        "network_requests_during_verification": 0,
        "renderer_smoke_tests": [],
    }
    if render_smoke:
        shell = shutil.which("pwsh.exe") or shutil.which("powershell.exe")
        assert shell, "PowerShell executable not found"
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
        validation_root = ROOT / "outputs/manifests" / ("renderer-validation-" + stamp)
        validation_root.mkdir()
        comparison_files = {
            "render-current-world-layout.ps1": [
                "World_Map_Generation_Wireframe.png", "World_Map_Reference_Chart.png"],
            "render-continent-layout.ps1": ["vael-generation-wireframe.png"],
            "render-other-continent-guides.ps1": [
                "avarra-generation-wireframe.png", "serevain-generation-wireframe.png",
                "nacre-generation-wireframe.png"],
        }
        for name in RENDERERS:
            output = validation_root / Path(name).stem
            completed = subprocess.run(
                [shell, "-NoProfile", "-NonInteractive", "-File",
                 str(ROOT / "geography/renderers" / name), "-OutputDirectory", str(output)],
                text=True, capture_output=True, timeout=120,
            )
            if completed.returncode:
                raise RuntimeError(f"Renderer failed: {name}\n{completed.stdout}\n{completed.stderr}")
            images = []
            for path in sorted(output.glob("*")):
                if path.suffix.lower() not in (".png", ".jpg", ".jpeg"):
                    continue
                with Image.open(path) as image:
                    size = list(image.size)
                    image.verify()
                images.append({"file": path.name, "dimensions": size, "sha256": sha256(path)})
            assert images, f"Renderer produced no images: {name}"
            comparisons = []
            for file_name in comparison_files.get(name, []):
                baseline = ROOT / "geography/wireframes" / file_name
                regenerated = output / file_name
                with Image.open(baseline) as before, Image.open(regenerated) as after:
                    identical = before.size == after.size and ImageChops.difference(
                        before.convert("RGB"), after.convert("RGB")).getbbox() is None
                comparisons.append({"file": file_name, "pixels_match_copied_baseline": identical})
            result["renderer_smoke_tests"].append({
                "renderer": name, "passed": True, "output_directory": str(output),
                "images": images, "baseline_comparisons": comparisons,
            })
    result["passed"] = True
    report = ROOT / "outputs/manifests/setup_validation.json"
    report.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"passed": True, "verified_assets": result["verified_assets"],
                      "renderer_smoke_tests": len(result["renderer_smoke_tests"]),
                      "report": str(report), "vertex_image_requests": 0}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--render-smoke", action="store_true")
    parser.add_argument("--verify-originals", action="store_true")
    args = parser.parse_args()
    verify(args.render_smoke, args.verify_originals)
