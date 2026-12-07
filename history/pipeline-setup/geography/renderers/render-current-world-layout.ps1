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
Assert-WireframeOutputs @('World_Map_Generation_Wireframe.png','World_Map_Reference_Chart.png')
Add-Type -AssemblyName System.Drawing
$root=$outputRoot
$data=Get-Content -LiteralPath (Join-Path $layoutRoot 'World_Map_Layout.json') -Raw | ConvertFrom-Json
$ink=[Drawing.SolidBrush]::new([Drawing.ColorTranslator]::FromHtml('#263e48'))
$font=[Drawing.Font]::new('Segoe UI',14)
$title=[Drawing.Font]::new('Segoe UI',23,[Drawing.FontStyle]::Bold)
$small=[Drawing.Font]::new('Segoe UI',11)
$land=[Drawing.SolidBrush]::new([Drawing.ColorTranslator]::FromHtml('#eee8d5'))
function Points($raw){
 $list=[Collections.Generic.List[Drawing.PointF]]::new()
 foreach($p in $raw){$list.Add([Drawing.PointF]::new([float]($p[0]+100),[float]($p[1]+50)))}
 return ,$list.ToArray()
}
function Stroke($raw,$color,$width){
 $pen=[Drawing.Pen]::new([Drawing.ColorTranslator]::FromHtml($color),$width)
 $g.DrawLines($pen,(Points $raw));$pen.Dispose()
}
foreach($annotated in @($false,$true)){
 $bmp=[Drawing.Bitmap]::new(1800,1200)
 $g=[Drawing.Graphics]::FromImage($bmp)
 $g.SmoothingMode=[Drawing.Drawing2D.SmoothingMode]::AntiAlias
 $g.TextRenderingHint=[Drawing.Text.TextRenderingHint]::AntiAliasGridFit
 $g.Clear([Drawing.ColorTranslator]::FromHtml('#dcebef'))
 foreach($c in $data.continents){
  $outline=Points $c.coastline
  $g.FillPolygon($land,$outline)
  $clip=[Drawing.Drawing2D.GraphicsPath]::new();$clip.AddPolygon($outline)
  $state=$g.Save();$g.SetClip($clip)
  foreach($r in $c.regions){
   $brush=[Drawing.SolidBrush]::new([Drawing.ColorTranslator]::FromHtml($r.color))
   $g.FillPolygon($brush,(Points $r.points));$brush.Dispose()
  }
  foreach($r in $c.ridges){Stroke $r '#8b8682' 3}
  foreach($r in $c.rivers){Stroke $r '#4a91b2' 1.6}
  $g.Restore($state);$clip.Dispose()
  $pen=[Drawing.Pen]::new([Drawing.ColorTranslator]::FromHtml('#365563'),2)
  $g.DrawPolygon($pen,$outline);$pen.Dispose()
  foreach($hub in $c.hubs){
   $x=$hub.position[0]+100;$y=$hub.position[1]+50
   $g.FillEllipse($ink,$x-2.5,$y-2.5,5,5)
   if($annotated){$g.DrawString($hub.name,$small,$ink,[float]($x+6),[float]($y-18))}
  }
  foreach($site in $c.minor_sites){
   $x=$site.position[0]+100;$y=$site.position[1]+50
   $g.FillEllipse($ink,$x-2,$y-2,4,4)
   if($annotated){$g.DrawString($site.name,$small,$ink,[float]($x+6),[float]($y-18))}
  }
 }
 if($annotated){
  $g.DrawString('World geography - updated Vael, established other continents',$title,$ink,45,25)
  $g.DrawString('North up. Blue: drainage; grey: mountain axes. All towns are tiny. Outlines share the source continent charts.',$font,$ink,47,75)
  foreach($entry in @(@('A1  AVARRA',180,400),@('B1  THE VAEL',680,190),@('C1  SEREVAIN',630,1040),@('D1  THE NACRE CROWN',1240,330))){$g.DrawString($entry[0],$font,$ink,[float]$entry[1],[float]$entry[2])}
  $g.DrawString('A1: wetland continent / Sedge Neck.  B1: northern alpine belt, western forest basin, small eastern adventure district.',$font,$ink,45,1120)
  $g.DrawString('C1: mountain water, western forest, dry eastern uplands.  D1: cliff shelves, cloud forest, maintained airship access.',$font,$ink,45,1150)
 }
 $name=if($annotated){'World_Map_Reference_Chart.png'}else{'World_Map_Generation_Wireframe.png'}
 $bmp.Save((Join-Path $root $name),[Drawing.Imaging.ImageFormat]::Png)
 $g.Dispose();$bmp.Dispose()
}
Write-Output 'Saved the current world reference chart and clean geographic wireframe.'
