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
Assert-WireframeOutputs @('The_Vael_Continent_Layout.png','vael-generation-wireframe.png')
Add-Type -AssemblyName System.Drawing
$root=$outputRoot
$data=Get-Content -LiteralPath (Join-Path $layoutRoot 'The_Vael_Continent_Layout.json') -Raw | ConvertFrom-Json
$bmp=[Drawing.Bitmap]::new(2000,1400)
$g=[Drawing.Graphics]::FromImage($bmp)
$g.SmoothingMode=[Drawing.Drawing2D.SmoothingMode]::AntiAlias
$g.TextRenderingHint=[Drawing.Text.TextRenderingHint]::AntiAliasGridFit
$g.Clear([Drawing.ColorTranslator]::FromHtml('#f7f8f5'))
$ink=[Drawing.SolidBrush]::new([Drawing.ColorTranslator]::FromHtml('#233c43'))
$font=[Drawing.Font]::new('Segoe UI',12)
$small=[Drawing.Font]::new('Segoe UI',10)
$title=[Drawing.Font]::new('Segoe UI',23,[Drawing.FontStyle]::Bold)
$heading=[Drawing.Font]::new('Segoe UI',14,[Drawing.FontStyle]::Bold)
$g.DrawString('THE VAEL - continental geography and location chart',$title,$ink,40,25)
$g.DrawString('North up. Tiny locations; broad northern mountains; connected rivers. Coordinates are proposals, not surveyed mileage.',$font,$ink,43,76)
$ox=55.0;$oy=150.0;$sx=13.7;$sy=14.0
function Points($raw){
  $a=[Collections.Generic.List[Drawing.PointF]]::new()
  foreach($p in $raw){$a.Add([Drawing.PointF]::new([float]($ox+$p[0]*$sx),[float]($oy+$p[1]*$sy)))}
  return ,$a.ToArray()
}
function Line($raw,$color,$width,$dash=$false){
  $pen=[Drawing.Pen]::new([Drawing.ColorTranslator]::FromHtml($color),$width)
  if($dash){$pen.DashStyle=[Drawing.Drawing2D.DashStyle]::Dash}
  $g.DrawLines($pen,(Points $raw));$pen.Dispose()
}
function Area($raw,$color){
  $brush=[Drawing.SolidBrush]::new([Drawing.ColorTranslator]::FromHtml($color))
  $g.FillPolygon($brush,(Points $raw));$brush.Dispose()
}
function Label($text,$x,$y,$width=350){$g.DrawString($text,$font,$ink,[Drawing.RectangleF]::new(($ox+$x*$sx),($oy+$y*$sy),$width,60))}
Area @(@(0,0),@(100,0),@(100,80),@(0,80)) '#e5eef0'
Area $data.coastline '#efe9d8'
foreach($region in $data.regions){Area $region.points $region.color}
foreach($ridge in $data.ridges){
  Line $ridge '#8c8580' 5
  foreach($p in $ridge){
    $x=$ox+$p[0]*$sx;$y=$oy+$p[1]*$sy
    $tri=[Drawing.PointF[]]@([Drawing.PointF]::new($x-8,$y+5),[Drawing.PointF]::new($x,$y-10),[Drawing.PointF]::new($x+8,$y+5))
    $g.FillPolygon([Drawing.Brushes]::WhiteSmoke,$tri)
    $g.DrawPolygon([Drawing.Pens]::Gray,$tri)
  }
}
foreach($river in $data.rivers){Line $river.points '#438dba' 2.5}
foreach($road in $data.roads){Line $road.points '#a07345' 2.2 $true}
Line $data.coastline '#3c5961' 2.5
$boxPen=[Drawing.Pen]::new([Drawing.ColorTranslator]::FromHtml('#8c6597'),1.7)
$boxPen.DashStyle=[Drawing.Drawing2D.DashStyle]::Dot
$g.DrawRectangle($boxPen,($ox+60*$sx),($oy+33*$sy),(7*$sx),(10.5*$sy))
Label 'Northern alpine belt' 39 13 290
Label 'Ironwood forest country' 16 40 340
Label 'Central plains' 41 53 260
Label 'Eastern coastal forest' 76 28 260
Label 'Living southern river country' 45 64 370
foreach($site in $data.sites){
  $x=$ox+$site[2]*$sx;$y=$oy+$site[3]*$sy
  $g.FillEllipse($ink,$x-3,$y-3,6,6)
  if($site[0] -eq 'W1'){
    $g.DrawString('W1 OAKHAVEN',$heading,$ink,[float]($x-155),[float]($y-28))
  } elseif($site[0] -notin @('E2','E3','E4','E5','W5','W9')) {
    $g.DrawString($site[0],$small,$ink,[float]($x+5),[float]($y-19))
  }
}
Label 'Small eastern adventure district' 67.5 36 420
Label 'Drowned March' 28 66 270
$g.DrawString('Geographic key',$heading,$ink,1500,150)
$ly=195
foreach($site in $data.sites){
  $g.DrawString(($site[0]+'  '+$site[1]),$font,$ink,[Drawing.RectangleF]::new(1500,$ly,470,45))
  $ly+=36
}
$notes=@(
'Blue: rivers join downhill; Oakhaven is beside the forest confluence.',
'Brown dashed: travel routes. West road joins south of Dead Man''s Curve.',
'Grey ridge lines: connected mountains across the north and down the interior.',
'Dotted box: reduced eastern district, retaining the approved local layout.',
'Green: forest; pale gold: plains; blue-green: wetlands; violet: local blight.',
'All coasts stay inside the image with ocean margins. Tiny dots are locations, not giant buildings.'
)
$ly=1010
foreach($note in $notes){$g.DrawString($note,$small,$ink,[Drawing.RectangleF]::new(1500,$ly,470,60));$ly+=55}
$g.DrawString('Western relative placement follows the supplied adventure maps; their enlarged landmark sizes are not continental dimensions.',$font,$ink,55,1310)
$bmp.Save((Join-Path $root 'The_Vael_Continent_Layout.png'),[Drawing.Imaging.ImageFormat]::Png)
$g.Dispose();$bmp.Dispose()
Write-Output 'Saved the current geographic chart: The_Vael_Continent_Layout.png'

# A clean geographic wireframe for generation: identical data, no labels,
# no enlarged buildings, and centered landscape ocean margins.
$bmp=[Drawing.Bitmap]::new(1800,1200)
$g=[Drawing.Graphics]::FromImage($bmp)
$g.SmoothingMode=[Drawing.Drawing2D.SmoothingMode]::AntiAlias
$g.Clear([Drawing.ColorTranslator]::FromHtml('#d8e8eb'))
$ox=200.0;$oy=100.0;$sx=14.0;$sy=12.0
Area $data.coastline '#efe9d8'
foreach($region in $data.regions){Area $region.points $region.color}
foreach($ridge in $data.ridges){Line $ridge '#8c8580' 5}
foreach($river in $data.rivers){Line $river.points '#438dba' 2}
foreach($road in $data.roads){Line $road.points '#a07345' 1.5 $true}
foreach($site in $data.sites){
  $x=$ox+$site[2]*$sx;$y=$oy+$site[3]*$sy
  $g.FillEllipse($ink,$x-2,$y-2,4,4)
}
Line $data.coastline '#3c5961' 2
$bmp.Save((Join-Path $root 'vael-generation-wireframe.png'),[Drawing.Imaging.ImageFormat]::Png)
$g.Dispose();$bmp.Dispose()
Write-Output 'Saved the matching clean geographic wireframe for generation.'
