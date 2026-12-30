#!/usr/bin/env python3
"""Render clean text-free generation wireframe and labeled reference chart from vael-v3-layout.json."""

from __future__ import annotations

import json
import math
import pathlib
from PIL import Image, ImageDraw, ImageFont

PACK_DIR = pathlib.Path(__file__).resolve().parent
LAYOUT_PATH = PACK_DIR / "vael-v3-layout.json"
GEN_OUT = PACK_DIR / "vael-v3-generation-wireframe.png"
REF_OUT = PACK_DIR / "vael-v3-reference-chart.png"

OCEAN_COLOR = "#d8e8eb"
LAND_BASE = "#efe9d8"
COAST_INK = "#355058"
RIDGE_COLOR = "#7d7671"
RIVER_COLOR = "#3d88b5"
ROAD_COLOR = "#9b6e42"
TEXT_INK = "#1f343b"
SUBTLE_TEXT = "#4a6168"
PANEL_BG = "#f6f7f3"


def load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = (
        [r"C:\Windows\Fonts\segoeuib.ttf", r"C:\Windows\Fonts\arialbd.ttf"]
        if bold
        else [r"C:\Windows\Fonts\segoeui.ttf", r"C:\Windows\Fonts\arial.ttf"]
    )
    for path in candidates:
        if pathlib.Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def scale_pts(pts: list[list[float]], ox: float, oy: float, sx: float, sy: float) -> list[tuple[float, float]]:
    return [(ox + p[0] * sx, oy + p[1] * sy) for p in pts]


def draw_dashed_polyline(
    draw: ImageDraw.ImageDraw,
    pts: list[tuple[float, float]],
    color: str,
    width: int,
    dash_len: float = 12.0,
    gap_len: float = 8.0,
) -> None:
    for i in range(len(pts) - 1):
        x0, y0 = pts[i]
        x1, y1 = pts[i + 1]
        seg = math.hypot(x1 - x0, y1 - y0)
        if seg < 1e-6:
            continue
        dx, dy = (x1 - x0) / seg, (y1 - y0) / seg
        dist = 0.0
        while dist < seg:
            end = min(dist + dash_len, seg)
            draw.line(
                [(x0 + dx * dist, y0 + dy * dist), (x0 + dx * end, y0 + dy * end)],
                fill=color,
                width=width,
            )
            dist += dash_len + gap_len


def render_map_layer(
    data: dict,
    width: int,
    height: int,
    ox: float,
    oy: float,
    sx: float,
    sy: float,
    line_scale: float = 1.0,
    draw_peak_chevrons: bool = False,
) -> Image.Image:
    # Render at 2x supersampling for crisp anti-aliased coastlines, rivers, and dashes.
    ss = 2
    W, H = width * ss, height * ss
    oxs, oys, sxs, sys_ = ox * ss, oy * ss, sx * ss, sy * ss
    ls = line_scale * ss

    coast = scale_pts(data["coastline"], oxs, oys, sxs, sys_)

    # Build coastline clip mask so biome polygons never bleed into the ocean.
    mask = Image.new("L", (W, H), 0)
    mask_draw = ImageDraw.Draw(mask)
    mask_draw.polygon(coast, fill=255)

    land = Image.new("RGB", (W, H), LAND_BASE)
    land_draw = ImageDraw.Draw(land)
    for region in data["regions"]:
        poly = scale_pts(region["points"], oxs, oys, sxs, sys_)
        land_draw.polygon(poly, fill=region["color"])

    canvas = Image.new("RGB", (W, H), OCEAN_COLOR)
    canvas.paste(land, (0, 0), mask)
    draw = ImageDraw.Draw(canvas)

    # Mountain ridge axes (with deliberate gap breaks north of Oakhaven).
    ridge_w = max(2, int(round(5 * ls)))
    for ridge in data["ridges"]:
        pts = scale_pts(ridge["points"], oxs, oys, sxs, sys_)
        draw.line(pts, fill=RIDGE_COLOR, width=ridge_w, joint="curve")
        if draw_peak_chevrons:
            r = 8.0 * ls
            for px, py in pts:
                tri = [(px - r, py + r * 0.55), (px, py - r * 1.1), (px + r, py + r * 0.55)]
                draw.polygon(tri, fill="#f3f5f6", outline="#5e5a56")

    # Rivers (strictly downhill single-channel outlets).
    river_w = max(2, int(round(2.4 * ls)))
    for river in data["rivers"]:
        pts = scale_pts(river["points"], oxs, oys, sxs, sys_)
        draw.line(pts, fill=RIVER_COLOR, width=river_w, joint="curve")

    # Dashed overland roads.
    road_w = max(1, int(round(1.8 * ls)))
    for road in data["roads"]:
        pts = scale_pts(road["points"], oxs, oys, sxs, sys_)
        draw_dashed_polyline(draw, pts, ROAD_COLOR, road_w, dash_len=9.0 * ls, gap_len=6.0 * ls)

    # The active Vael outline is closed on all sides.
    coast_w = max(2, int(round(2.4 * ls)))
    draw.line([*coast, coast[0]], fill=COAST_INK, width=coast_w, joint="curve")

    # Tiny site markers (square for hubs, circle for sites, hollow ring for offshore wreck).
    for site in data["sites"]:
        x = oxs + site["x"] * sxs
        y = oys + site["y"] * sys_
        kind = site.get("kind", "site")
        if kind == "hub":
            r = 4.2 * ls
            draw.rectangle([x - r, y - r, x + r, y + r], fill=TEXT_INK)
        elif kind == "offshore":
            r = 3.8 * ls
            draw.ellipse([x - r, y - r, x + r, y + r], outline=TEXT_INK, width=max(1, int(round(1.6 * ls))))
        elif kind == "landmark":
            r = 2.6 * ls
            draw.ellipse([x - r, y - r, x + r, y + r], fill="#566e75")
        else:
            r = 3.0 * ls
            draw.ellipse([x - r, y - r, x + r, y + r], fill=TEXT_INK)

    return canvas.resize((width, height), Image.Resampling.LANCZOS)


def render_generation_wireframe(data: dict) -> None:
    w, h = data["output_size"]
    cw, ch = data["canvas"]
    scale = min(w / cw, h / ch)
    img = render_map_layer(data, w, h, ox=(w - cw * scale) / 2, oy=(h - ch * scale) / 2,
                           sx=scale, sy=scale, line_scale=1.05)
    img.save(GEN_OUT, format="PNG")
    print(f"Saved generation wireframe: {GEN_OUT} ({img.size[0]}x{img.size[1]})")


def draw_callout(
    draw: ImageDraw.ImageDraw,
    text: str,
    tx: float,
    ty: float,
    lx: float,
    ly: float,
    font: ImageFont.ImageFont,
    align: str = "left",
) -> None:
    draw.line([(tx, ty), (lx, ly)], fill="#496068", width=1)
    bbox = draw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    pad_x, pad_y = 5, 2
    if align == "right":
        bx0 = lx - tw - pad_x * 2
    elif align == "center":
        bx0 = lx - tw / 2 - pad_x
    else:
        bx0 = lx
    by0 = ly - th / 2 - pad_y
    draw.rounded_rectangle([bx0, by0, bx0 + tw + pad_x * 2, by0 + th + pad_y * 2 + 2], radius=3, fill="#fbfcf9", outline="#c2ccd0")
    draw.text((bx0 + pad_x, by0 + pad_y - 1), text, fill=TEXT_INK, font=font)


def render_reference_chart(data: dict) -> None:
    W, H = 2200, 1400
    map_x, map_y, map_w, map_h = 40, 115, 1620, 1080
    cw, ch = data["canvas"]
    scale = min(map_w / cw, map_h / ch)
    offset_x = (map_w - cw * scale) / 2
    offset_y = (map_h - ch * scale) / 2

    chart = Image.new("RGB", (W, H), PANEL_BG)
    map_img = render_map_layer(data, map_w, map_h, ox=offset_x, oy=offset_y, sx=scale, sy=scale, line_scale=0.95, draw_peak_chevrons=True)
    chart.paste(map_img, (map_x, map_y))

    draw = ImageDraw.Draw(chart)
    draw.rectangle([map_x, map_y, map_x + map_w, map_y + map_h], outline="#9eb0b5", width=2)

    title_f = load_font(28, bold=True)
    sub_f = load_font(15)
    head_f = load_font(18, bold=True)
    label_f = load_font(13, bold=True)
    key_f = load_font(13)
    small_f = load_font(12)

    draw.text((40, 24), "THE VAEL — Geography reference chart (v3)", fill=TEXT_INK, font=title_f)
    draw.text(
        (40, 68),
        "North up. Same geometry as the generation wireframe. Site symbols are schematic.",
        fill=SUBTLE_TEXT,
        font=sub_f,
    )

    def pt(gx: float, gy: float) -> tuple[float, float]:
        return (map_x + offset_x + gx * scale, map_y + offset_y + gy * scale)

    # Non-overlapping callout annotations.
    callouts = [
        ("NW Ironwood Forest", 19.0, 24.0, 2.0, 10.5, "left"),
        ("Wooded Mountain Passes", 34.0, 34.5, 1.5, 32.5, "left"),
        ("Reliquary & Ghost Woods", 33.5, 17.5, 2.0, 6.0, "left"),
        ("W1 Oakhaven", 43.0, 43.0, 12.0, 44.5, "left"),
        ("Compact Drowned March", 21.5, 59.0, 1.5, 67.5, "left"),
        ("Central Living Plains", 49.0, 56.0, 35.5, 58.0, "center"),
        ("Clean River Mouth (No Delta)", 44.0, 72.0, 44.0, 76.2, "center"),
        ("H1 Eagle's Nest", 64.0, 21.0, 53.5, 18.0, "right"),
        ("Talon Outpost", 71.0, 26.0, 77.5, 18.2, "left"),
        ("T-junction", 72.0, 29.0, 78.5, 23.8, "left"),
        ("H2 Ilyrath", 85.5, 34.0, 98.5, 24.5, "right"),
        ("Limestone overlook", 65.5, 35.5, 60.5, 41.2, "center"),
        ("West Ravine Gate", 71.8, 44.6, 65.0, 47.0, "right"),
        ("Highland Meadow", 76.0, 44.0, 79.0, 41.2, "left"),
        ("Elen-Solaar", 79.5, 38.5, 84.5, 36.8, "left"),
        ("Cliffharbor", 88.5, 45.8, 98.5, 56.2, "right"),
        ("The Harrowed Lands", 72.0, 55.0, 81.5, 67.5, "left"),
        ("Clean SE Outlet (No Delta)", 61.5, 68.5, 60.0, 76.2, "center"),
    ]
    for text, gx, gy, lx, ly, align in callouts:
        tx, ty = pt(gx, gy)
        clx, cly = pt(lx, ly)
        draw_callout(draw, text, tx, ty, clx, cly, label_f, align=align)

    # North indicator inside top-right corner of map panel.
    nx, ny = map_x + map_w - 42, map_y + 52
    draw.text((nx - 6, ny - 32), "N", fill=TEXT_INK, font=head_f)
    draw.line([(nx, ny - 8), (nx, ny + 26)], fill=TEXT_INK, width=3)
    draw.polygon([(nx, ny - 12), (nx - 7, ny + 2), (nx + 7, ny + 2)], fill=TEXT_INK)

    # Right sidebar legend and site key.
    rx = 1690
    y = 115
    draw.text((rx, y), "Biome & Feature Legend", fill=TEXT_INK, font=head_f)
    y += 32
    legend_items = [(region["color"], region["name"]) for region in data["regions"]]
    for col, label in legend_items:
        draw.rectangle([rx, y + 2, rx + 20, y + 17], fill=col, outline="#5d7076")
        draw.text((rx + 29, y), label, fill=TEXT_INK, font=key_f)
        y += 20

    y += 14
    draw.text((rx, y), "Symbol Key", fill=TEXT_INK, font=head_f)
    y += 28
    draw.line([(rx, y + 8), (rx + 26, y + 8)], fill=RIDGE_COLOR, width=5)
    draw.text((rx + 34, y), "Mountain ridge (gaps = passes)", fill=TEXT_INK, font=key_f)
    y += 22
    draw.line([(rx, y + 8), (rx + 26, y + 8)], fill=RIVER_COLOR, width=3)
    draw.text((rx + 34, y), "Single-channel river / stream", fill=TEXT_INK, font=key_f)
    y += 22
    draw_dashed_polyline(draw, [(rx, y + 8), (rx + 26, y + 8)], ROAD_COLOR, 2, 7, 5)
    draw.text((rx + 34, y), "Overland road / access track", fill=TEXT_INK, font=key_f)
    y += 22
    draw.rectangle([rx + 9, y + 4, rx + 17, y + 12], fill=TEXT_INK)
    draw.text((rx + 34, y), "Hub settlement (tiny scale)", fill=TEXT_INK, font=key_f)
    y += 22
    draw.ellipse([rx + 9, y + 4, rx + 17, y + 12], fill=TEXT_INK)
    draw.text((rx + 34, y), "Site / anchor (tiny scale)", fill=TEXT_INK, font=key_f)
    y += 22
    draw.ellipse([rx + 9, y + 4, rx + 17, y + 12], outline=TEXT_INK, width=2)
    draw.text((rx + 34, y), "Offshore flagship wreck", fill=TEXT_INK, font=key_f)

    y += 34
    draw.text((rx, y), "Site Index", fill=TEXT_INK, font=head_f)
    y += 28
    for site in data["sites"]:
        draw.text((rx, y), f"{site['id']:>3}  {site['name']}", fill=TEXT_INK, font=small_f)
        y += 18

    draw.text(
        (40, 1226),
        "Wooded passes connect Oakhaven and Ironwood. Rivers exit through single channels. Drowned March stays compact.",
        fill=SUBTLE_TEXT,
        font=sub_f,
    )
    draw.text(
        (40, 1252),
        "The Harrowed Verge stays inland. The living southeast coast continues below Cliffharbor. The two gates are distinct.",
        fill=SUBTLE_TEXT,
        font=sub_f,
    )

    chart.save(REF_OUT, format="PNG")
    print(f"Saved reference chart: {REF_OUT} ({chart.size[0]}x{chart.size[1]})")


def main() -> None:
    data = json.loads(LAYOUT_PATH.read_text(encoding="utf-8"))
    render_generation_wireframe(data)
    render_reference_chart(data)


if __name__ == "__main__":
    main()
