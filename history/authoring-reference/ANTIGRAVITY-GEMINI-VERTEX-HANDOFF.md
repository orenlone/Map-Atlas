# Antigravity Gemini: working Vertex AI image-generation handoff

This document describes the method actually used successfully on this Windows computer. It does not grant authority to generate images, change IAM, or rerun existing jobs. Follow the user's current instructions. Start with read-only discovery; do not assume your terminal has the same access as Codex.

## Discover the installed tools and authenticated account

Use PowerShell. The gcloud launcher may not be on PATH. The verified local path is:

```powershell
$cloudCli = 'C:\Users\Internet Outreach\AppData\Local\Google\Cloud SDK\google-cloud-sdk\bin\gcloud.cmd'
Test-Path -LiteralPath $cloudCli
& $cloudCli --version
& $cloudCli auth list --filter=status:ACTIVE --format='value(account)'
& $cloudCli config get-value project
python --version
```

Previously verified account: agromancyoffice@gmail.com
Project: agro-5noh; number: 716890503361
Bucket: gs://daves-tokens-1-usa
These are prior observations, not a promise that your current session is authenticated. If a check fails, report the actual error. Do not ask for passwords, print access tokens, change IAM, enable APIs, or start a new login without resolving the specific need with the user.

Google Cloud CLI (gcloud) is distinct from Gemini CLI and Antigravity. gcloud supplies an OAuth token; Python sends a direct HTTPS request to Vertex AI. No image-generation SDK or Gemini CLI is required for this working method.

## Working route and exact request

Model actually used: gemini-3.1-flash-image
Method: direct generateContent on Vertex AI, NOT the asynchronous batchPredictionJobs service.
Endpoint:

https://aiplatform.googleapis.com/v1/projects/agro-5noh/locations/global/publishers/google/models/gemini-3.1-flash-image:generateContent

For a JSONL record shaped as {"request": {...}}, send only the inner request object as the HTTPS body. Keep the JSONL wrapper when storing the source file; remove that wrapper when calling generateContent.

```json
{
  "contents": [{"role": "user", "parts": [{"text": "USER'S EXACT APPROVED PROMPT"}]}],
  "generationConfig": {
    "responseModalities": ["TEXT", "IMAGE"],
    "imageConfig": {"aspectRatio": "3:2", "imageSize": "4K"}
  }
}
```

## Minimal Python request example

This example incurs Google Cloud image-generation usage when run. Use only for specifically authorized requests. Do not run it merely to verify tool availability.

```python
import base64, json, pathlib, struct, subprocess, urllib.request

cloud_cli = r'C:\Users\Internet Outreach\AppData\Local\Google\Cloud SDK\google-cloud-sdk\bin\gcloud.cmd'
endpoint = 'https://aiplatform.googleapis.com/v1/projects/agro-5noh/locations/global/publishers/google/models/gemini-3.1-flash-image:generateContent'
source = pathlib.Path(r'C:\Work\DungeonDraft\Maps\eagles-nest-small-scale\v1\prompts\batch-json\eagles_nest_all_buildings_batch_v4.jsonl')
# Example only: choose the user-approved ORIGINAL request number, not blindly row 1.
request_number = 1
row = json.loads(source.read_text(encoding='utf-8-sig').splitlines()[request_number - 1])
# Use a dedicated run directory and never overwrite existing accepted assets.
output = pathlib.Path(r'C:\Work\DungeonDraft\Asset_Storage\Vael\approved-new-run\pngs')
output.mkdir(parents=True, exist_ok=True)
# Capture privately. Never print, log, or persist this token.
token = subprocess.run([cloud_cli, 'auth', 'print-access-token'], capture_output=True, text=True, check=True).stdout.strip()
request = urllib.request.Request(endpoint, data=json.dumps(row['request']).encode('utf-8'), headers={
    'Authorization': 'Bearer ' + token,
    'Content-Type': 'application/json',
    'x-goog-user-project': 'agro-5noh',
})
with urllib.request.urlopen(request, timeout=900) as response:
    result = json.load(response)
image_count = 0
for candidate in result.get('candidates', []):
    for part in candidate.get('content', {}).get('parts', []):
        if part.get('thought'):
            continue
        inline = part.get('inlineData') or part.get('inline_data')
        if not inline:
            continue
        mime = inline.get('mimeType') or inline.get('mime_type')
        data = base64.b64decode(inline['data'], validate=True)
        if mime != 'image/png' or not data.startswith(b'\x89PNG\r\n\x1a\n'):
            raise ValueError('Output is not a native PNG')
        width, height = struct.unpack('>II', data[16:24])
        if max(width, height) < 4000:
            raise ValueError(f'Output below requested 4K: {width}x{height}')
        target = output / f'{request_number:02d}-part-{image_count}.png'
        with target.open('xb') as file:
            file.write(data)
        image_count += 1
        print(target, width, height)
if not image_count:
    raise RuntimeError('No final PNG returned; inspect finishReason and promptFeedback without logging image base64')
```

## Lessons from the actual runs

- The first seven ground requests succeeded through direct calls launched concurrently. Native outputs were 5056 x 3392 PNGs. Seven concurrent calls are an application choice, not a required API limit.
- Longer building runs hit many HTTP 429 responses. Use a bounded worker pool, honor Retry-After when available, and use backoff with jitter. Reduce concurrency if rejection persists. Do not continuously relaunch rejected requests.
- Refresh the OAuth token during long runs. A token captured once for the entire run led to later 401 failures. The existing corrected runner obtains a token before each attempt. A production implementation can cache it and refresh safely before expiry.
- Retry explicit 429 rejections with bounded backoff. Do not blindly retry ambiguous timeouts: an image could already have generated and another request could incur duplicate charges.
- Save each PNG and checkpoint immediately. Resume only unfinished ORIGINAL request IDs, verify saved files, and preserve original numbering even after splitting JSONL files.
- A response can contain multiple image parts. Preserve valid final images; skip thought parts. A successful HTTP response without a final image is not a successful asset.
- Verify PNG signature, dimensions, and image decoding. PNG does NOT imply transparency. Our transparency-prompt test returned RGB PNGs with no alpha channel. Fake checkerboards are not transparency. The user currently says not to worry about transparency; do not rewrite prompts to chase it.
- Keep existing images, rejected images, revised outputs, and generation metadata distinguishable. A rejected image was rendered; do not count it as never generated.
- Do not claim API results match every Agent Platform UI setting. The UI may expose different models or settings; equivalence has not been established here.
- Vertex asynchronous batch jobs imported inputs but failed during execution. Some previous row errors mentioned a 10,485,760-byte payload limit; another URI-delivery experiment hit a permission error. These observations do NOT prove that 4K batch generation is universally unsupported. Do not repeat broad claims or change IAM to guess at a fix.
- For the user's approved current work, use direct Flash unless instructed otherwise. Do not switch to Pro or silently use another image model.
- Let Python wait and checkpoint. Avoid frequent AI-driven polling and repetitive status messages that consume assistant quota. Report live counts when the user asks; never present a stale manifest as current without its timestamp.

## Existing project files: inspect before reuse

Source JSONL (87 requests):
C:\Work\DungeonDraft\Maps\eagles-nest-small-scale\v1\prompts\batch-json\eagles_nest_all_buildings_batch_v4.jsonl

Project output root:
C:\Work\DungeonDraft\Asset_Storage\Vael

Building PNGs:
C:\Work\DungeonDraft\Asset_Storage\Vael\buildings87-v4\pngs

Rejected originals:
C:\Work\DungeonDraft\Asset_Storage\Vael\buildings87-v4\rejected-too-isometric

Perspective redos approved by the user (strict overhead direction, not the discussed 65-degree alternative):
C:\Work\DungeonDraft\Asset_Storage\Vael\buildings87-v4\perspective-redo\pngs

Corrected building runner (refreshes token, resumes successes):
C:\Work\DungeonDraft\Asset_Storage\Vael\buildings87-v4\resume_remaining_flash.py

Redo runner:
C:\Work\DungeonDraft\Asset_Storage\Vael\buildings87-v4\perspective-redo\resume_redo.py

These scripts are RUN-SPECIFIC, not generic turnkey commands. Inspect source hashes, selected IDs, manifests, existing PNGs, and active Python processes before running anything. Do not start duplicate jobs. Some headers and route labels in copied scripts are historical; executable settings and actual manifests determine behavior. ZIP creation must handle originals moved into the rejected folder; do not assume every completed record is still under pngs. Build the ZIP from verified existing paths and validate its contents before reporting it complete.

## First response requested from Antigravity

Perform only the read-only CLI/Python checks above and inspect relevant existing scripts and manifests. Report: tool availability, active account, project, exact endpoint/model, existing active jobs, and how you will avoid rerendering successes. Wait for the user's specific generation instruction before issuing paid requests. If terminal access is unavailable in your environment, say so rather than assuming that Google Cloud itself is unavailable.

## Official references

Google image generation documentation:
https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-generation

Google Cloud CLI authorization:
https://cloud.google.com/sdk/docs/authorizing

The executable request example above follows the route verified in this project; consult current Google documentation when deliberately changing models or request fields.
