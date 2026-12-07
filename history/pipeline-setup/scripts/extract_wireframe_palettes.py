"""Document existing local wireframe palettes without changing any artwork.

Reads only this workspace's copied renderers/layouts and writes the palette JSON.
Uses the Python standard library; performs no network requests or rendering.
"""

from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RENDERERS = ROOT / "geography" / "renderers"
LAYOUTS = ROOT / "geography" / "layouts"
OUTPUT = ROOT / "config" / "wireframe_palettes.json"

NAMED_COLORS = {
    "WhiteSmoke": "#F5F5F5",
    "Gray": "#808080",
    "DarkSlateGray": "#2F4F4F",
}


def color(value: str, **extra: object) -> dict:
    """Canonical exact RGB value; no artistic normalization is performed."""
    hex_value = NAMED_COLORS.get(value, value).upper()
    assert re.fullmatch(r"#[0-9A-F]{6}", hex_value), value
    result = {
        "hex": hex_value,
        "rgb": [int(hex_value[i:i + 2], 16) for i in (1, 3, 5)],
    }
    if value in NAMED_COLORS:
        result["system_drawing_name"] = value
    return result | extra


def local_path(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def scan_renderer(filename: str) -> dict:
    path = RENDERERS / filename
    text = path.read_text(encoding="utf-8-sig")
    occurrences: dict[str, list[dict]] = {}
    rgba = []
    for line_number, line in enumerate(text.splitlines(), 1):
        for value in sorted(set(re.findall(r"#[0-9a-fA-F]{6}\b", line))):
            occurrences.setdefault(value.upper(), []).append({
                "line": line_number, "expression": line.strip(),
            })
        for name in re.findall(r"(?:Brushes|Pens)\]::(\w+)", line):
            if name not in NAMED_COLORS:
                raise ValueError(f"Unknown named color in {path}:{line_number}: {name}")
            occurrences.setdefault(NAMED_COLORS[name], []).append({
                "line": line_number, "expression": line.strip(),
                "system_drawing_name": name,
            })
        for numbers in re.findall(r"FromArgb\(([\d, ]+)\)", line):
            values = [int(part.strip()) for part in numbers.split(",")]
            if len(values) == 4:
                alpha, red, green, blue = values
                rgba.append({
                    "hex": f"#{red:02X}{green:02X}{blue:02X}",
                    "rgb": [red, green, blue], "alpha": alpha,
                    "rgba": [red, green, blue, alpha], "line": line_number,
                    "expression": line.strip(),
                })
    return {
        "renderer": local_path(path),
        "literal_colors": [color(value, occurrences=refs)
                           for value, refs in sorted(occurrences.items())],
        "rgba_colors": rgba,
    }


def region_colors(filename: str) -> dict:
    path = LAYOUTS / filename
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    records = []
    if "continents" in data:
        collections = [(c.get("key"), c.get("name"), c.get("regions", []),
                        f"/continents/{i}/regions")
                       for i, c in enumerate(data["continents"])]
    else:
        collections = [("vael", "The Vael", data.get("regions", []), "/regions")]
    for key, name, regions, pointer in collections:
        for index, region in enumerate(regions):
            label = region.get("name", region.get("kind"))
            entry = {
                "continent_key": key, "continent_name": name,
                "region_name": region.get("name"), "kind": region.get("kind"),
                "label": label, "json_pointer": f"{pointer}/{index}/color",
                **color(region["color"]),
            }
            if region["color"].lower() == "#d4c6dd":
                entry["meaning"] = "Serevain inhabited subterranean/cavern margins; not blight or an evil surface biome."
            elif label == "Harrowed scar":
                entry["meaning"] = "Local Harrowed blight/scar in The Vael; distinct from Serevain cavern habitation."
            records.append(entry)
    return {"layout": local_path(path), "regions": records}


def main() -> None:
    profiles = {
        "original_atlas_sheets": {
            "renderer": "render-wireframes.ps1",
            "output_dimensions": [1600, 1100],
            "colors": {
                "canvas_and_actual_exterior": "#f7fafb",
                "continental_land_base": "#f7f5ed", "world_land_base": "#e4ece7",
                "ink_and_coast": "#213c4b", "muted_text": "#516c79",
                "indicative_connections": "#647d87", "rivers": "#39849d",
                "grid_and_contours": "#bdcbd0", "ridges": "#788590",
                "snow": "#e8f0f5", "forest": "#d8e8d7",
                "wetland": "#cde6e0", "upland": "#eee0c8",
                "mountain": "#dedfe6", "cloud": "#dedff0",
                "blight": "#e6d8e9", "declared_water_palette": "#d7eaf1",
            },
            "symbols": [
                {"role": "coast", "shape": "polygon outline", "color_role": "ink_and_coast", "width_px": 3},
                {"role": "river", "shape": "polyline", "color_role": "rivers", "width_px": 3},
                {"role": "ridge", "shape": "polyline with triangular peak strokes and pale elliptical contours", "color_role": "ridges", "width_px": 2},
                {"role": "indicative_hub_connection", "shape": "dashed polyline", "color_role": "indicative_connections", "width_px": 2},
                {"role": "hub", "shape": "filled square", "size_px": [12, 12], "color_role": "ink_and_coast"},
                {"role": "small_site_or_landing", "shape": "unfilled circle", "size_px": [10, 10], "color_role": "ink_and_coast"},
                {"role": "terrain_zone", "shape": "filled ellipse clipped to coastline", "color_role": "named terrain category"},
                {"role": "airship_hub_terminal", "shape": "outlined rectangular text node", "size_px": [164, 58]},
                {"role": "airship_minor_terminal", "shape": "outlined elliptical text node", "size_px": [164, 58]},
            ],
            "notes": [
                "The Water palette entry is declared, but open exterior is the pale canvas color, not automatically the Water swatch.",
                "This historical renderer has hardcoded geometry, text, north arrows and legends; it is not clean finished-map artwork.",
                "The old legend combines 'cloud / cavern'; later JSONs explicitly distinguish Serevain subterranean habitation.",
            ],
        },
        "current_world": {
            "renderer": "render-current-world-layout.ps1",
            "layout": "World_Map_Layout.json", "output_dimensions": [1800, 1200],
            "colors": {"ocean": "#dcebef", "land_base": "#eee8d5", "ink_and_sites": "#263e48", "ridges": "#8b8682", "rivers": "#4a91b2", "coast": "#365563"},
            "symbols": [
                {"role": "coast", "shape": "polygon outline", "width_px": 2, "color_role": "coast"},
                {"role": "ridge", "shape": "polyline", "width_px": 3, "color_role": "ridges"},
                {"role": "river", "shape": "polyline", "width_px": 1.6, "color_role": "rivers"},
                {"role": "hub", "shape": "filled circle", "diameter_px": 5, "color_role": "ink_and_sites"},
                {"role": "minor_site", "shape": "filled circle", "diameter_px": 4, "color_role": "ink_and_sites"},
                {"role": "region", "shape": "filled polygon clipped to coastline", "color_source": "World_Map_Layout.json region.color"},
            ],
        },
        "vael_continent": {
            "renderer": "render-continent-layout.ps1", "layout": "The_Vael_Continent_Layout.json",
            "output_dimensions": {"annotated": [2000, 1400], "generation": [1800, 1200]},
            "colors": {"annotated_canvas": "#f7f8f5", "annotated_ocean_box": "#e5eef0", "generation_ocean": "#d8e8eb", "land_base": "#efe9d8", "ink_and_sites": "#233c43", "ridges": "#8c8580", "rivers": "#438dba", "roads": "#a07345", "coast": "#3c5961", "district_box": "#8c6597", "annotated_peak_fill": "WhiteSmoke", "annotated_peak_outline": "Gray"},
            "symbols": [
                {"role": "coast", "shape": "polygon polyline", "color_role": "coast", "width_px": {"annotated": 2.5, "generation": 2}},
                {"role": "ridge", "shape": "polyline; annotated chart also adds filled triangles", "width_px": 5, "color_role": "ridges"},
                {"role": "river", "shape": "polyline", "width_px": {"annotated": 2.5, "generation": 2}, "color_role": "rivers"},
                {"role": "road", "shape": "dashed polyline", "width_px": {"annotated": 2.2, "generation": 1.5}, "color_role": "roads"},
                {"role": "site", "shape": "filled circle", "diameter_px": {"annotated": 6, "generation": 4}, "color_role": "ink_and_sites"},
                {"role": "eastern_adventure_district", "shape": "dotted rectangle, annotated chart only", "width_px": 1.7, "color_role": "district_box"},
                {"role": "region", "shape": "filled polygon", "color_source": "The_Vael_Continent_Layout.json region.color"},
            ],
        },
        "other_continents": {
            "renderer": "render-other-continent-guides.ps1", "layout": "Other_Continents_Layout.json", "output_dimensions": [1800, 1200],
            "colors": {"ocean": "#d9e8ec", "land_base": "#e8dfca", "ridges": "#817e7c", "rivers": "#448bb1", "coast": "#385762", "hubs_and_sites": "DarkSlateGray"},
            "symbols": [
                {"role": "coast", "shape": "polygon outline", "width_px": 2, "color_role": "coast"},
                {"role": "ridge", "shape": "polyline", "width_px": 5, "color_role": "ridges"},
                {"role": "river", "shape": "polyline", "width_px": 2.5, "color_role": "rivers"},
                {"role": "hub", "shape": "filled square", "size_px": [6, 6], "color_role": "hubs_and_sites"},
                {"role": "site", "shape": "filled circle", "diameter_px": 3.6, "color_role": "hubs_and_sites"},
                {"role": "region", "shape": "filled polygon clipped to coastline", "color_source": "Other_Continents_Layout.json region.color"},
            ],
        },
        "talon_local_correction": {
            "renderer": "draw-talon-try-1-wireframe.ps1", "output_dimensions": [1100, 860],
            "colors": {"canvas": "#f8faf8", "ink": "#223e46", "local_ground": "#f1ecdc", "tended_elven_grounds": "#d4e1c9", "roads_and_tracks": "#9d724b", "tower": "#b6c8d3", "house_roofs": "#c6d2da", "cliff_edge": "#7b8084", "box_outlines": "DarkSlateGray"},
            "symbols": [
                {"role": "roads_and_tracks", "shape": "solid polylines", "width_px": {"main_roads": 5, "cargo_and_public": 3, "east_cave_track": 2}, "color_role": "roads_and_tracks"},
                {"role": "tower_and_roofs", "shape": "filled rectangles with DarkSlateGray outlines"},
                {"role": "cliff", "shape": "solid polyline", "width_px": 4, "color_role": "cliff_edge"},
            ],
            "notes": ["Diagram is a local labeled correction guide with hardcoded coordinates; not a continental GIS layer or an API inpainting mask."],
        },
    }

    scans = {}
    for profile in profiles.values():
        filename = profile["renderer"]
        scans[filename] = scan_renderer(filename)
        profile["renderer"] = local_path(RENDERERS / filename)
        if "layout" in profile:
            profile["layout"] = local_path(LAYOUTS / profile["layout"])
        profile["colors"] = {role: color(value) for role, value in profile["colors"].items()}

    result = {
        "schema_version": 1,
        "workspace_root": str(ROOT),
        "source_inventory": "config/consolidated_inventory.json",
        "purpose": "Unified inventory of exact existing wireframe colors and symbols, retaining renderer-specific profiles.",
        "scope": "Geographic guide diagrams only; these swatches do not prescribe the finished illustrated map's artistic palette.",
        "notes": [
            "No original renderer or layout was changed by this extraction.",
            "There was no single shared source palette. This document records differences rather than silently normalizing them.",
            "Colors are exact authored values; antialiasing creates additional intermediate pixel colors not listed here.",
            "Lavender Serevain cavern margins (#D4C6DD) mean inhabited underground country, not evil or surface blight.",
            "Vael Harrowed scar (#B9A4BF) is a separate local blight designation.",
            "Symbols and line widths refer to each renderer's output pixels, not geographic distances.",
            "Renderer source line references below refer to the copied local scripts at extraction time.",
        ],
        "profiles": profiles,
        "layout_region_colors": [region_colors(filename) for filename in (
            "World_Map_Layout.json", "The_Vael_Continent_Layout.json", "Other_Continents_Layout.json")],
        "renderer_color_evidence": list(scans.values()),
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"output": str(OUTPUT), "profiles": len(profiles),
                      "layout_region_records": sum(len(x["regions"]) for x in result["layout_region_colors"])}))


if __name__ == "__main__":
    main()
