# Build an index from the local world-only narrative. No external source access.
$ErrorActionPreference = 'Stop'
$atlasRoot = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
$sourcePath = Join-Path $atlasRoot 'sources\shared\world-plan.md'
$outputPath = Join-Path $atlasRoot 'locations\location_register.json'
$text = [IO.File]::ReadAllText($sourcePath)
$sites = [Collections.Generic.List[object]]::new()
$matches = [regex]::Matches($text,'(?ms)^\*\*(S\d{3})\s+(.+?)\.\*\*\s*(.*?)(?=^\*\*S\d{3}\s|^#{2,3}\s|\z)')
foreach ($match in $matches) {
    $id = $match.Groups[1].Value
    $number = [int]$id.Substring(1)
    $land = if ($number -le 40) {'the-vael'} elseif ($number -le 80) {'avarra'} elseif ($number -le 120) {'serevain'} else {'the-nacre-crown'}
    $sites.Add([ordered]@{id=$id;name=$match.Groups[2].Value;land_key=$land;description=$match.Groups[3].Value.Trim();source='sources/shared/world-plan.md';source_line=1+([regex]::Matches($text.Substring(0,$match.Index),'\n')).Count;status='working world lore; not a catalog record'})
}
$hubs = [Collections.Generic.List[object]]::new()
$terminals = [Collections.Generic.List[object]]::new()
$routes = [Collections.Generic.List[object]]::new()
$lineNumber = 0
foreach ($line in ($text -split '\r?\n')) {
    $lineNumber++
    if ($line -notmatch '^\|\s*(H\d+\s|T\d{2}\s*\||R\d{2}\s*\|)') { continue }
    $cells = @($line.Trim().Trim('|').Split('|') | ForEach-Object {$_.Trim()})
    if ($cells[0] -match '^(H\d+)\s+(.+)$') {
        $hubs.Add([ordered]@{id=$Matches[1];name=$Matches[2];place_and_footprint=$cells[1];culture_and_purpose=$cells[2];story_premise=$cells[3];source_line=$lineNumber})
    } elseif ($cells[0] -match '^T\d{2}$') {
        $terminals.Add([ordered]@{id=$cells[0];name=$cells[1];type_and_purpose=$cells[2];location_reference=$cells[3];source_line=$lineNumber})
    } elseif ($cells[0] -match '^R\d{2}$') {
        $routes.Add([ordered]@{id=$cells[0];cells=$cells[1..($cells.Count-1)];source_line=$lineNumber})
    }
}
if ($sites.Count -ne 140 -or @($sites.id|Sort-Object -Unique).Count -ne 140 -or $hubs.Count -ne 7 -or $terminals.Count -ne 16 -or $routes.Count -ne 18) {
    throw "Register coverage mismatch: sites=$($sites.Count), hubs=$($hubs.Count), terminals=$($terminals.Count), routes=$($routes.Count)"
}
$parent = Split-Path -Path $outputPath -Parent
if (-not (Test-Path -LiteralPath $parent)) { New-Item -ItemType Directory -Path $parent | Out-Null }
[ordered]@{schema_version=1;source='sources/shared/world-plan.md';source_sha256=(Get-FileHash -LiteralPath $sourcePath -Algorithm SHA256).Hash.ToLowerInvariant();notes='Local world index. H/T/S/R IDs are scoped atlas identifiers, not canonical NPC IDs; marker codes use separate namespaces. Route cells retain original table order.';small_places=$sites;hubs=$hubs;terminals=$terminals;routes=$routes} | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath $outputPath -Encoding utf8
[ordered]@{path=$outputPath;small_places=$sites.Count;hubs=$hubs.Count;terminals=$terminals.Count;routes=$routes.Count} | ConvertTo-Json
