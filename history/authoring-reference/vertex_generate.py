#!/usr/bin/env python3
r"""
vertex_generate.py - Standardized Vertex AI Battlemap Generation Runner

Usage:
    py -B C:\Work\DungeonDraft\Maps\WS\scripts\vertex_generate.py \
        --prompt-file "C:\Work\DungeonDraft\Maps\WS\prompts\my_prompt.txt" \
        --ref "C:\Work\DungeonDraft\Maps\1\set-1-bottom-composite.png" "Palette Master: Authentic D&D/Pathfinder colors" \
        --ref "C:\Work\DungeonDraft\Maps\1\valley-floor-pure-4k.png" "Perspective Master: 90-degree zenith top-down" \
        --aspect-ratio "3:2" \
        --output "C:\Work\DungeonDraft\Maps\WS\new-render\my_map-raw-4k.png" \
        --preview-dir "C:\Users\Internet Outreach\.gemini\antigravity\brain\2c832b20-d5b5-435d-8e9b-7bd0a25cbda3"
"""

import argparse
import base64
import io
import json
import os
import pathlib
import subprocess
import sys
import time
import urllib.error
import urllib.request
from PIL import Image

# Fixed Environment Constants
GCLOUD_CMD = r'C:\Users\Internet Outreach\AppData\Local\Google\Cloud SDK\google-cloud-sdk\bin\gcloud.cmd'
VERTEX_ENDPOINT = 'https://aiplatform.googleapis.com/v1/projects/agro-5noh/locations/global/publishers/google/models/gemini-3.1-flash-image:generateContent'

def get_auth_token():
    """Obtains a fresh OAuth2 bearer token from the local Google Cloud SDK."""
    if not os.path.exists(GCLOUD_CMD):
        raise FileNotFoundError(f"Google Cloud SDK not found at: {GCLOUD_CMD}")
    res = subprocess.run([GCLOUD_CMD, 'auth', 'print-access-token'], capture_output=True, text=True, check=True)
    token = res.stdout.strip()
    if not token:
        raise RuntimeError("Empty token returned by gcloud auth print-access-token.")
    return token

def encode_image(image_path, max_dim=2048):
    """Encodes a local image to base64 JPEG data within the dimension limits."""
    path = pathlib.Path(image_path)
    if not path.exists():
        raise FileNotFoundError(f"Reference image does not exist: {path}")
    with Image.open(path) as img:
        img_rgb = img.convert('RGB')
        w, h = img_rgb.size
        scale = min(max_dim / max(w, h), 1.0)
        resized = img_rgb.resize((int(w * scale), int(h * scale)), Image.Resampling.LANCZOS)
        buf = io.BytesIO()
        resized.save(buf, format='JPEG', quality=95)
        return base64.b64encode(buf.getvalue()).decode('utf-8')

def build_payload(prompt_text, references, aspect_ratio="3:2", image_size="4K"):
    """
    Constructs the Gemini 3.1 Flash Image generateContent payload.
    references is a list of tuples: [(path, label_text), ...]
    """
    parts = [{"text": prompt_text}]

    for idx, (ref_path, label) in enumerate(references, start=1):
        b64_data = encode_image(ref_path, max_dim=1536)
        label_text = f"Image {idx}: {label}" if label else f"Image {idx}: Reference Master"
        parts.append({"text": label_text})
        parts.append({"inlineData": {"mimeType": "image/jpeg", "data": b64_data}})

    payload = {
        "contents": [
            {
                "role": "user",
                "parts": parts
            }
        ],
        "generationConfig": {
            "imageConfig": {
                "aspectRatio": aspect_ratio,
                "imageSize": image_size
            }
        }
    }
    return payload

def run_generation(payload, output_path, preview_path=None):
    """Submits the payload to Vertex AI, writes the 4K PNG, and creates an in-thread JPEG preview."""
    token = get_auth_token()
    req_data = json.dumps(payload).encode('utf-8')
    req = urllib.request.Request(
        VERTEX_ENDPOINT,
        data=req_data,
        headers={
            'Authorization': f'Bearer {token}',
            'Content-Type': 'application/json',
            'Cache-Control': 'no-cache, no-store, must-revalidate',
            'Pragma': 'no-cache'
        },
        method='POST'
    )

    out_file = pathlib.Path(output_path)
    out_file.parent.mkdir(parents=True, exist_ok=True)

    print(f"Submitting request to Vertex AI ({VERTEX_ENDPOINT})...")
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=240) as resp:
            data = json.loads(resp.read().decode('utf-8'))
    except urllib.error.HTTPError as e:
        err_msg = e.read().decode('utf-8', errors='replace')
        print(f"HTTP Error {e.code}: {err_msg}", file=sys.stderr)
        raise

    duration = time.time() - t0
    print(f"Vertex AI responded in {duration:.1f}s.")

    candidates = data.get('candidates', [])
    if not candidates:
        raise RuntimeError(f"No candidates returned by Vertex AI: {json.dumps(data, indent=2)}")

    parts = candidates[0].get('content', {}).get('parts', [])
    saved = False
    for p in parts:
        if 'inlineData' in p:
            raw_bytes = base64.b64decode(p['inlineData']['data'])
            with open(out_file, 'wb') as f:
                f.write(raw_bytes)
            print(f"SUCCESS: Saved 4K master map to: {out_file}")
            saved = True

            with Image.open(out_file) as img:
                print(f"Dimensions: {img.size}, Mode: {img.mode}")
                if preview_path:
                    prev_p = pathlib.Path(preview_path)
                    prev_p.parent.mkdir(parents=True, exist_ok=True)
                    scale = 1400 / img.width
                    preview = img.resize((1400, int(img.height * scale)), Image.Resampling.LANCZOS)
                    preview.convert('RGB').save(prev_p, 'JPEG', quality=88)
                    print(f"SUCCESS: Saved in-thread preview to: {prev_p}")
            break

    if not saved:
        raise RuntimeError(f"Model returned response without inlineData image part:\n{json.dumps(data, indent=2)}")

def main():
    parser = argparse.ArgumentParser(description="Vertex AI Battlemap Generator Runner")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--prompt", type=str, help="Raw prompt string")
    group.add_argument("--prompt-file", type=str, help="Path to text file containing prompt")

    parser.add_argument("--ref", action="append", nargs=2, metavar=("IMAGE_PATH", "LABEL"),
                        help="Add reference image with label. Can be specified multiple times.")
    parser.add_argument("--aspect-ratio", choices=["3:2", "2:3", "16:9", "1:1"], default="3:2",
                        help="Aspect ratio (default: 3:2 landscape; 2:3 for portrait)")
    parser.add_argument("--image-size", default="4K", help="Image resolution tier (default: 4K)")
    parser.add_argument("--output", required=True, type=str, help="Output 4K PNG file path")
    parser.add_argument("--preview", type=str, default=None, help="Output preview JPEG file path")
    parser.add_argument("--preview-dir", type=str, default=None,
                        help="Directory to save preview (filename will match output stem)")

    args = parser.parse_args()

    if args.prompt_file:
        with open(args.prompt_file, 'r', encoding='utf-8') as pf:
            prompt_text = pf.read().strip()
    else:
        prompt_text = args.prompt.strip()

    references = args.ref if args.ref else []

    preview_path = args.preview
    if not preview_path and args.preview_dir:
        stem = pathlib.Path(args.output).stem
        preview_path = os.path.join(args.preview_dir, f"{stem}_preview.jpg")

    payload = build_payload(prompt_text, references, aspect_ratio=args.aspect_ratio, image_size=args.image_size)
    run_generation(payload, args.output, preview_path)

if __name__ == '__main__':
    main()
