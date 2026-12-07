# One-time approved metadata migration. No artwork, catalog writes or network.
[CmdletBinding()]
param()
$ErrorActionPreference = 'Stop'
$atlasRoot = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
$appRoot = [IO.Path]::GetFullPath((Join-Path $atlasRoot '..\Map-App'))
$planPath = Join-Path $atlasRoot 'docs\migration.md'
$manifestPath = Join-Path $atlasRoot 'manifests\metadata-migration.json'
if (Test-Path -LiteralPath $manifestPath) { throw 'Migration manifest already exists; refusing to duplicate the migration.' }
$entries = [Collections.Generic.List[object]]::new()
$group = ''

function Get-LandKey([string]$Name) {
    if ($Name -match '^avarra') { return 'avarra' }
    if ($Name -match '^serevain') { return 'serevain' }
    if ($Name -match '^nacre') { return 'the-nacre-crown' }
    if ($Name -match '^(the-vael|talon)') { return 'the-vael' }
    return 'shared'
}

function Get-Target([string]$Source,[string]$Group) {
    $name = [IO.Path]::GetFileName($Source)
    if ($Group -in @('A','B')) { return $null } # approved world-only derivatives are recorded separately
    if ($name -eq 'World_Map_Layout.json' -or $name -eq 'The_Vael_Continent_Layout.json' -or $name -eq 'Other_Continents_Layout.json') { return "geography/layouts/$name" }
    if ($name -in @('Continent_Key_Markers.json','Regional_Reference_Markers.json','Closer_Continent_Inputs.json')) { return "geography/markers/$name" }
    if ($Group -eq 'C') {
        if ($Source -match '\\continent-key-set-v1\\') { return "locations/legacy-keys/$name" }
        if ($name -eq 'Map_Reference_Keys.md') { return 'locations/legacy-keys/map-reference-keys.md' }
        if ($name -eq 'Overlay_Preflight.json') { return 'history/location-keys/overlay-preflight.json' }
        if ($name -eq 'AGENTS.md') { return 'history/owner-rules/source-root-rules.md' }
        if ($name -like '*.prompt.txt' -or $name -like '*-prompt.txt') { return "history/map-prompts/shared/$name" }
        return "history/generation-source/$name"
    }
    if ($Group -eq 'D') {
        if ($name -eq 'Avarra_Southeast_Revision_v4.md') { return 'sources/avarra/southeast-amendment.md' }
        if ($name -eq 'The_Vael_Continent_Map_Plan.md') { return 'sources/the-vael/map-plan.md' }
        $land = Get-LandKey $name
        $extension = [IO.Path]::GetExtension($name)
        if ($extension -eq '.txt') { return "history/map-prompts/$land/$name" }
        if ($extension -eq '.json') { return "history/image-provenance/$land/$name" }
        if ($extension -in @('.py','.ps1')) { return "history/generation-source/$name" }
        return "history/map-management/$name"
    }
    if ($Group -eq 'E') {
        if ($name -eq 'AGENTS.md') { return 'history/owner-rules/selected-art-rules.md' }
        return "history/map-prompts/$(Get-LandKey $name)/$name"
    }
    if ($Group -eq 'F') {
        if ($name -eq 'wireframe_palettes.json') { return 'config/wireframe_palettes.json' }
        if ($name -eq 'consolidated_inventory.json') { return 'manifests/prior-consolidated-inventory.json' }
        if ($name -eq 'pipeline_config.json') { return 'history/pipeline-setup/app-config-before-atlas.json' }
        $relative = [IO.Path]::GetRelativePath($appRoot, $Source).Replace('\','/')
        return "history/pipeline-setup/$relative"
    }
    if ($Group -eq 'G') { return "history/authoring-reference/$name" }
    if ($Group -eq 'H') {
        if ($Source.StartsWith('C:\temp-new-content\prompt-term-test\',[StringComparison]::OrdinalIgnoreCase)) {
            $relative = $Source.Substring('C:\temp-new-content\prompt-term-test\'.Length).Replace('\','/')
            return "history/style-research/terms/$relative"
        }
        $relative = $Source.Substring('C:\temp-new-content\continent-maps\Style-Tests\'.Length).Replace('\','/')
        return "history/style-research/preparation/$relative"
    }
    throw "Unrecognized source group: $Group"
}

foreach ($line in Get-Content -LiteralPath $planPath) {
    if ($line -match '^### ([A-H])\. ') { $group = $Matches[1] }
    if ($line -notmatch '^\| \[([^\]]+)\]\(<[^>]+>\) \| (\d+) \| ([a-f0-9]{64}) \|$') { continue }
    $source = $Matches[1]
    if (-not [IO.Path]::IsPathRooted($source)) { $source = Join-Path $atlasRoot $source }
    $source = [IO.Path]::GetFullPath($source)
    $plannedHash = $Matches[3]
    if (-not (Test-Path -LiteralPath $source -PathType Leaf)) { throw "Missing approved metadata source: $source" }
    if ($source -match '\\Severed_Valleys_Lore_Catalog\\' -or $source -match '^C:\\Work\\DungeonDraft\\Maps\\1\\') { throw "Excluded source: $source" }
    $sourceItem = Get-Item -LiteralPath $source
    $sourceHash = (Get-FileHash -LiteralPath $source -Algorithm SHA256).Hash.ToLowerInvariant()
    $targetRelative = Get-Target $source $group
    if ($null -eq $targetRelative) {
        $entries.Add([ordered]@{source_path=$source;source_sha256=$sourceHash;source_byte_size=$sourceItem.Length;source_group=$group;status='world-only derivative; see world-extracts.json';planned_sha256=$plannedHash})
        continue
    }
    $target = [IO.Path]::GetFullPath((Join-Path $atlasRoot $targetRelative))
    if (-not $target.StartsWith($atlasRoot.TrimEnd('\')+'\',[StringComparison]::OrdinalIgnoreCase)) { throw "Unsafe destination: $target" }
    $sameExisting = $false
    if (Test-Path -LiteralPath $target) {
        if ((Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash.ToLowerInvariant() -ne $sourceHash) { throw "Refusing conflicting destination: $target" }
        $sameExisting = $true
    } else {
        $parent = Split-Path -Path $target -Parent
        if (-not (Test-Path -LiteralPath $parent)) { New-Item -ItemType Directory -Path $parent | Out-Null }
        Copy-Item -LiteralPath $source -Destination $target
    }
    $targetHash = (Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($targetHash -ne $sourceHash) { throw "Copy verification failed: $target" }
    $entries.Add([ordered]@{source_path=$source;destination_path=$target;relative_path=$targetRelative;source_sha256=$sourceHash;destination_sha256=$targetHash;byte_size=$sourceItem.Length;copy_verified=$true;deduplicated_existing_copy=$sameExisting;source_group=$group;planned_sha256=$plannedHash;source_changed_since_plan=($sourceHash -ne $plannedHash);status='historical text' })
}
if ($entries.Count -ne 186) { throw "Expected 186 planned sources; found $($entries.Count)" }
$originalsVerified = 0
foreach ($entry in $entries) {
    if ($entry.source_path.StartsWith('C:\temp-new-content\',[StringComparison]::OrdinalIgnoreCase) -or $entry.source_path.StartsWith('C:\Work\',[StringComparison]::OrdinalIgnoreCase)) {
        if ((Get-FileHash -LiteralPath $entry.source_path -Algorithm SHA256).Hash.ToLowerInvariant() -ne $entry.source_sha256) { throw "Original changed: $($entry.source_path)" }
        $originalsVerified++
    }
}
$collectionRoot = [IO.Path]::GetFullPath((Join-Path $atlasRoot '..')) + '\'
foreach ($entry in $entries) {
    foreach ($key in @('source_path','destination_path')) {
        if ($entry.Contains($key) -and $entry[$key].StartsWith($collectionRoot,[StringComparison]::OrdinalIgnoreCase)) {
            $entry[$key] = [IO.Path]::GetRelativePath($atlasRoot, $entry[$key]).Replace('\','/')
        }
    }
}
$manifest = [ordered]@{
    schema_version=1;completed_at_utc=[DateTime]::UtcNow.ToString('o');atlas_root='.';
    source_count=$entries.Count;verified_source_originals=$originalsVerified;
    image_files_copied=0;vertex_requests=0;catalog_records_copied=0;
    excluded='Dedicated Vey adventure data; generated map artwork; raw image payloads; canonical catalog records';
    notes='Core geometry/keys are promoted by atlas-config.json; other uncurated source text is historical. World-only narrative derivatives are documented separately.';
    files=$entries
}
$manifest | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath $manifestPath -Encoding utf8
[ordered]@{manifest=$manifestPath;planned_sources=$entries.Count;verified_copies=@($entries|Where-Object {$_.copy_verified}).Count;unique_destinations=@($entries|Where-Object {$_.destination_path}|ForEach-Object {$_.destination_path}|Sort-Object -Unique).Count;originals_verified=$originalsVerified;images_copied=0;vertex_requests=0} | ConvertTo-Json
