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
Assert-WireframeOutputs @('talon-try-1-wireframe.png')
Add-Type -AssemblyName System.Drawing
$root=$outputRoot
$bmp=[Drawing.Bitmap]::new(1100,860)
$g=[Drawing.Graphics]::FromImage($bmp)
$g.SmoothingMode=[Drawing.Drawing2D.SmoothingMode]::AntiAlias
$g.TextRenderingHint=[Drawing.Text.TextRenderingHint]::AntiAliasGridFit
$g.Clear([Drawing.ColorTranslator]::FromHtml('#f8faf8'))
$ink=[Drawing.SolidBrush]::new([Drawing.ColorTranslator]::FromHtml('#223e46'))
$font=[Drawing.Font]::new('Segoe UI',12)
$bold=[Drawing.Font]::new('Segoe UI',14,[Drawing.FontStyle]::Bold)
$g.DrawString('LOCAL WIREFRAME - only the single masked rectangle',$bold,$ink,35,18)
$g.DrawString('North up. Same painted style as the source map. Outside this rectangle stays unchanged.',$font,$ink,35,50)
$sx=4.0;$sy=4.0;$ox=80-930*$sx;$oy=95-318*$sy
function Pt($a){return [Drawing.PointF]::new(($ox+$a[0]*$sx),($oy+$a[1]*$sy))}
function Path($a,$color,$width){
 $p=[Drawing.Pen]::new([Drawing.ColorTranslator]::FromHtml($color),$width)
 $pts=[Collections.Generic.List[Drawing.PointF]]::new()
 foreach($b in $a){$pts.Add((Pt $b))}
 $g.DrawLines($p,$pts.ToArray());$p.Dispose()
}
function Box($x,$y,$w,$h,$color){
 $p=Pt @($x,$y);$b=[Drawing.SolidBrush]::new([Drawing.ColorTranslator]::FromHtml($color))
 $g.FillRectangle($b,$p.X,$p.Y,($w*$sx),($h*$sy));$b.Dispose()
 $g.DrawRectangle([Drawing.Pens]::DarkSlateGray,$p.X,$p.Y,($w*$sx),($h*$sy))
}
function Text($s,$x,$y,$w=400){$p=Pt @($x,$y);$g.DrawString($s,$font,$ink,[Drawing.RectangleF]::new($p.X,$p.Y,$w,65))}
Box 930 318 235 177 '#f1ecdc'
Box 978 408 150 26 '#d4e1c9'
Path @(@(1030,318),@(1050,343),@(1090,363),@(1134,386)) '#9d724b' 5
Path @(@(930,390),@(1000,390),@(1053,389),@(1108,388),@(1134,386),@(1165,390)) '#9d724b' 5
Path @(@(1000,390),@(967,416),@(984,438)) '#9d724b' 3
Path @(@(1053,389),@(1038,416),@(1038,450)) '#9d724b' 3
Path @(@(1108,388),@(1148,420),@(1157,493)) '#9d724b' 2
Box 1102 333 16 32 '#b6c8d3'
Box 1085 356 16 10 '#c6d2da'
Box 1119 356 16 10 '#c6d2da'
Box 982 438 52 21 '#c6d2da'
Box 1042 440 52 22 '#c6d2da'
Text "Road from Eagle's Nest" 995 320 350
Text 'TALON OUTPOST' 1093 328 260
Text 'Tower + two small roofs' 1083 369 300
Text 'T' 1136 389 50
Text 'WEST ROAD' 932 380 220
Text 'EAST ROAD' 1137 379 220
Text 'cargo' 964 399 130
Text 'public' 1039 397 130
Text 'east cave track' 1114 400 180
Text 'leafy, tended elven grounds' 984 412 500
Text '1A: WEST ELVEN HOUSE' 982 464 245
Text '1B: EAST ELVEN HOUSE' 1043 466 245
Path @(@(930,465),@(970,487),@(1035,492),@(1100,480),@(1165,455)) '#7b8084' 4
Text 'High shelf / cliffs below' 934 482 380
$g.DrawString('Two low horizontal elven houses; no tall tower at Vey. The only outpost tower is north of the T.',$font,$ink,35,815)
$bmp.Save((Join-Path $root 'talon-try-1-wireframe.png'),[Drawing.Imaging.ImageFormat]::Png)
$g.Dispose();$bmp.Dispose()
