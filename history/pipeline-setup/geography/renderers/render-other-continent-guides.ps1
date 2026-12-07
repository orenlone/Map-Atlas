# Consolidated local renderer. Original geography and colors are preserved.
[CmdletBinding()]
param(
    [string]$OutputDirectory = (Join-Path $PSScriptRoot '..\wireframes'),
    [switch]$Overwrite
)
$ErrorActionPreference = 'Stop'
$appRoot = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..\..'))
$layoutRoot = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..\layouts'))
$outputRoot = [IO.Path]::GetFullPath($OutputDirectory)
$appPrefix = $appRoot.TrimEnd([IO.Path]::DirectorySeparatorChar) + [IO.Path]::DirectorySeparatorChar
if (-not $outputRoot.StartsWith($appPrefix, [StringComparison]::OrdinalIgnoreCase)) {
    throw "OutputDirectory must be inside the consolidated app workspace: $appRoot"
}
# Reject redirected ancestors so an app-local path cannot write through a junction.
$checkAncestor = $outputRoot
while ($checkAncestor -and $checkAncestor.Length -ge $appRoot.Length) {
    if (Test-Path -LiteralPath $checkAncestor) {
        $checkItem = Get-Item -LiteralPath $checkAncestor -Force
        if (($checkItem.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0) {
            throw "OutputDirectory cannot pass through a reparse point: $checkAncestor"
        }
    }
    if ($checkAncestor -eq $appRoot) { break }
    $checkAncestor = Split-Path -Path $checkAncestor -Parent
}
if (-not (Test-Path -LiteralPath $outputRoot)) {
    New-Item -ItemType Directory -Path $outputRoot | Out-Null
}
function Assert-WireframeOutputs([string[]]$Names) {
    foreach ($name in $Names) {
        if ([IO.Path]::GetFileName($name) -ne $name) { throw "Expected an output filename: $name" }
        $candidate = Join-Path $outputRoot $name
        if ((Test-Path -LiteralPath $candidate) -and -not $Overwrite) {
            throw "Output already exists; choose a new -OutputDirectory or explicitly use -Overwrite: $candidate"
        }
    }
}
Add-Type -AssemblyName System.Drawing
$root=$outputRoot
$data=Get-Content -LiteralPath (Join-Path $layoutRoot 'Other_Continents_Layout.json') -Raw | ConvertFrom-Json
Assert-WireframeOutputs @($data.continents | ForEach-Object { $_.key + '-generation-wireframe.png' })
function Points($raw){
 $pts=[Collections.Generic.List[Drawing.PointF]]::new()
 foreach($p in $raw){$pts.Add([Drawing.PointF]::new([float]($ox+$p[0]*$scale),[float]($oy+$p[1]*$scale)))}
 return ,$pts.ToArray()
}
function Stroke($raw,$color,$width){
 $pen=[Drawing.Pen]::new([Drawing.ColorTranslator]::FromHtml($color),$width)
 $g.DrawLines($pen,(Points $raw));$pen.Dispose()
}
foreach($c in $data.continents){
 $xx=@($c.coastline | ForEach-Object {$_[0]});$yy=@($c.coastline | ForEach-Object {$_[1]})
 $minx=($xx|Measure-Object -Minimum).Minimum;$maxx=($xx|Measure-Object -Maximum).Maximum
 $miny=($yy|Measure-Object -Minimum).Minimum;$maxy=($yy|Measure-Object -Maximum).Maximum
 $scale=[Math]::Min(1100/($maxx-$minx),780/($maxy-$miny))
 $ox=900-(($minx+$maxx)/2)*$scale;$oy=600-(($miny+$maxy)/2)*$scale
 $bmp=[Drawing.Bitmap]::new(1800,1200)
 $g=[Drawing.Graphics]::FromImage($bmp)
 $g.SmoothingMode=[Drawing.Drawing2D.SmoothingMode]::AntiAlias
 $g.Clear([Drawing.ColorTranslator]::FromHtml('#d9e8ec'))
 $outline=Points $c.coastline
 $land=[Drawing.SolidBrush]::new([Drawing.ColorTranslator]::FromHtml('#e8dfca'))
 $g.FillPolygon($land,$outline);$land.Dispose()
 $clip=[Drawing.Drawing2D.GraphicsPath]::new();$clip.AddPolygon($outline)
 $state=$g.Save();$g.SetClip($clip)
 foreach($r in $c.regions){
  $b=[Drawing.SolidBrush]::new([Drawing.ColorTranslator]::FromHtml($r.color))
  $g.FillPolygon($b,(Points $r.points));$b.Dispose()
 }
 foreach($r in $c.ridges){Stroke $r '#817e7c' 5}
 foreach($r in $c.rivers){Stroke $r '#448bb1' 2.5}
 $g.Restore($state);$clip.Dispose()
 foreach($site in $c.sites){
  $x=$ox+$site.position[0]*$scale;$y=$oy+$site.position[1]*$scale
  $g.FillEllipse([Drawing.Brushes]::DarkSlateGray,$x-1.8,$y-1.8,3.6,3.6)
 }
 foreach($hub in $c.hubs){
  $x=$ox+$hub.position[0]*$scale;$y=$oy+$hub.position[1]*$scale
  $g.FillRectangle([Drawing.Brushes]::DarkSlateGray,$x-3,$y-3,6,6)
 }
 $pen=[Drawing.Pen]::new([Drawing.ColorTranslator]::FromHtml('#385762'),2)
 $g.DrawPolygon($pen,$outline);$pen.Dispose()
 $bmp.Save((Join-Path $root ($c.key+'-generation-wireframe.png')),[Drawing.Imaging.ImageFormat]::Png)
 $g.Dispose();$bmp.Dispose()
}
Write-Output 'Saved three continent wireframes with generous ocean margins from the established geography and sites.'
