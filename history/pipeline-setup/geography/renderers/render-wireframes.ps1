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
Assert-WireframeOutputs @('01-world.png','02-vael-locations.png','03-vael-terrain.png','04-avarra-locations.png','05-avarra-terrain.png','06-serevain-locations.png','07-serevain-terrain.png','08-nacre-locations.png','09-nacre-terrain.png','10-airship-routes.png','contact-sheet.jpg')
# This original atlas embeds its geometry; it has no external layout dependency.
Add-Type -AssemblyName System.Drawing
$atlasOutput = $outputRoot
$atlasInk = [System.Drawing.ColorTranslator]::FromHtml('#213c4b')
$atlasMuted = [System.Drawing.ColorTranslator]::FromHtml('#516c79')
$atlasCoastPen = [System.Drawing.Pen]::new($atlasInk, 3)
$atlasRoadPen = [System.Drawing.Pen]::new([System.Drawing.ColorTranslator]::FromHtml('#647d87'), 2)
$atlasRoadPen.DashStyle = [System.Drawing.Drawing2D.DashStyle]::Dash
$atlasRiverPen = [System.Drawing.Pen]::new([System.Drawing.ColorTranslator]::FromHtml('#39849d'), 3)
$atlasFinePen = [System.Drawing.Pen]::new([System.Drawing.ColorTranslator]::FromHtml('#bdcbd0'), 1)
$atlasRidgePen = [System.Drawing.Pen]::new([System.Drawing.ColorTranslator]::FromHtml('#788590'), 2)
$atlasTitleFont = [System.Drawing.Font]::new('Segoe UI', 27, [System.Drawing.FontStyle]::Bold)
$atlasHeadingFont = [System.Drawing.Font]::new('Segoe UI', 17, [System.Drawing.FontStyle]::Bold)
$atlasTextFont = [System.Drawing.Font]::new('Segoe UI', 15)
$atlasLabelFont = [System.Drawing.Font]::new('Segoe UI', 12)
$atlasSmallFont = [System.Drawing.Font]::new('Segoe UI', 11)
$atlasBrush = [System.Drawing.SolidBrush]::new($atlasInk)
$atlasMutedBrush = [System.Drawing.SolidBrush]::new($atlasMuted)
$atlasColors = @{Snow='#e8f0f5'; Forest='#d8e8d7'; Wetland='#cde6e0'; Upland='#eee0c8'; Mountain='#dedfe6'; Cloud='#dedff0'; Blight='#e6d8e9'; Water='#d7eaf1'; Land='#f7f5ed'}

function Convert-AtlasPoints([string]$PointText, [float]$OffsetX=0, [float]$OffsetY=0, [float]$Scale=1) {
    $pointList = [System.Collections.Generic.List[System.Drawing.PointF]]::new()
    foreach ($pairText in $PointText.Split(';')) {
        $pair = $pairText.Split(',')
        $pointList.Add([System.Drawing.PointF]::new($OffsetX + [float]$pair[0]*$Scale, $OffsetY + [float]$pair[1]*$Scale))
    }
    return ,$pointList.ToArray()
}

function New-AtlasCanvas([string]$Title, [string]$Subtitle) {
    $script:atlasBitmap = [System.Drawing.Bitmap]::new(1600,1100)
    $script:atlasGraphics = [System.Drawing.Graphics]::FromImage($script:atlasBitmap)
    $script:atlasGraphics.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
    $script:atlasGraphics.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::AntiAliasGridFit
    $script:atlasGraphics.Clear([System.Drawing.ColorTranslator]::FromHtml('#f7fafb'))
    $script:atlasGraphics.DrawString($Title,$atlasTitleFont,$atlasBrush,45,28)
    $script:atlasGraphics.DrawString($Subtitle,$atlasTextFont,$atlasMutedBrush,[System.Drawing.RectangleF]::new(47,84,1500,52))
    $script:atlasGraphics.DrawLine($atlasFinePen,45,145,1550,145)
    $script:atlasGraphics.DrawString('DRAFT  /  schematic relationships, not measured distances',$atlasSmallFont,$atlasMutedBrush,45,1054)
    $script:atlasGraphics.DrawString('N',$atlasHeadingFont,$atlasBrush,1020,165)
    $script:atlasGraphics.DrawLine($atlasCoastPen,1033,224,1033,196)
    $script:atlasGraphics.DrawLine($atlasCoastPen,1033,196,1026,206)
    $script:atlasGraphics.DrawLine($atlasCoastPen,1033,196,1040,206)
}

function Write-AtlasLabel([string]$Caption, [float]$X, [float]$Y, [float]$Width=200, [float]$Height=46, [bool]$Backing=$true) {
    if ($Backing) {
        $backBrush = [System.Drawing.SolidBrush]::new([System.Drawing.Color]::FromArgb(230,247,250,251))
        $script:atlasGraphics.FillRectangle($backBrush,$X-3,$Y-2,$Width,$Height)
        $backBrush.Dispose()
    }
    $script:atlasGraphics.DrawString($Caption,$atlasLabelFont,$atlasBrush,[System.Drawing.RectangleF]::new($X,$Y,$Width,$Height))
}

function Write-AtlasSidebar([string]$Heading, [string[]]$Paragraphs) {
    $script:atlasGraphics.DrawString($Heading,$atlasHeadingFont,$atlasBrush,1130,182)
    $sidebarY=236
    foreach ($paragraph in $Paragraphs) {
        $textRect=[System.Drawing.RectangleF]::new(1130,$sidebarY,420,100)
        $script:atlasGraphics.DrawString($paragraph,$atlasTextFont,$atlasBrush,$textRect)
        $sidebarY += 121
    }
}

function Save-AtlasCanvas([string]$Name) {
    $targetPath=Join-Path $atlasOutput $Name
    $script:atlasBitmap.Save($targetPath,[System.Drawing.Imaging.ImageFormat]::Png)
    $script:atlasGraphics.Dispose()
    $script:atlasBitmap.Dispose()
}

$atlasScenes=@{
    Vael=@{
        Name='The Vael'; Prefix=2
        Outline='430,35;590,45;630,110;760,120;790,200;920,255;880,340;950,425;875,510;920,590;860,720;720,700;620,640;510,710;345,685;240,730;130,650;90,500;150,410;100,315;180,260;200,150;330,170'
        Zones=@(@('Snow',370,30,330,190),@('Forest',140,275,490,365),@('Wetland',150,590,390,160),@('Mountain',650,155,285,450),@('Blight',725,575,210,150))
        Rivers=@('600,140;590,280;460,385;340,480;260,650','750,300;720,430;790,540;830,690')
        Ridge='490,100;600,180;700,260;790,350;790,450;835,520'
        Hubs=@(@(740,285,"H1 Eagle's Nest",710,235),@(325,485,'H2 Ilyrath',220,500))
        Sites=@(@(745,360,'Needlewash Gorge',670,355),@(825,420,'Talon / Cloudhook',820,375),@(875,458,"Vey's Fortress",850,445),@(850,510,'Elen-Solaar',880,505),@(780,545,'Highland Meadow / West Gate',540,545),@(800,615,'Harrowed Verge / Vael-Solaar',635,615),@(840,700,'Sanctuary / T04',720,710),@(285,235,'Reliquary / Ghost Woods',100,192),@(330,295,'Switchbacks / T06',115,275),@(260,350,'Iron Canopy Outpost',80,340),@(250,435,'Ada-Rell / T16',100,420),@(330,465,'Logging camp',375,430),@(240,650,'Drowned March / T05',120,665))
        TerrainLabels=@(@('Northern glacial heights',365,75),@('Alpine spine',710,190),@('Living Boughs / wet forest',200,465),@('Western valleys',240,385),@('Basin-side wetlands',160,630),@('Harrowed magical overlay',685,640))
        LocationNotes=@('H1 and H2: two hubs with distinct alpine and woodland cultures.','S001-S020: alpine shelves, small gates, meadow, and Harrowed approach.','S021-S040: living forest, northern route, selected basin sites, and the distant March.','The Drowned March is on the basin side. It is not adjacent to the Harrowed Verge.','T01-T07 and T16: eight landing destinations. Route lines indicate connections, not short distances.','Named anchors show existing adventure relationships; proposed coastline fills the wider world.')
        TerrainNotes=@('Outline: long northern shoulder, broad western forest bulge, jagged alpine east, two southern projections.','Highest: northern glacial country and the eastern alpine spine. Cold follows both latitude and elevation.','Wet winds feed forests and western river valleys; sheltered lower shelves support meadows and orchards.','Western runoff reaches the basin-side wetlands. Southern alpine streams cut separate deep corridors.','The Harrowed Verge is a magical blight overlay. The surrounding continent supports living cultures.','Cultures: alpine elves and goliaths; woodland elves and firbolgs; established dwarf and human communities.')
    }
    Avarra=@{
        Name='Avarra'; Prefix=4
        Outline='420,50;600,90;710,160;690,250;870,310;960,385;880,430;730,400;700,500;610,600;450,700;260,670;160,560;100,420;140,290;250,230;300,130'
        Zones=@(@('Upland',220,100,430,220),@('Forest',130,270,320,300),@('Wetland',330,300,565,400),@('Forest',400,260,180,170))
        Rivers=@('440,160;460,270;550,365;640,460;600,610;480,685','550,365;390,465;290,600;265,670','640,460;760,430;920,385')
        Ridge='315,160;365,200;415,250'
        Hubs=@(@(490,320,'H3 Dawnmere',350,285),@(630,480,'H4 Bellwater',655,475))
        Sites=@(@(850,370,'Fen Lantern / T08',755,335),@(755,395,'Sedge Neck to The Vael',730,415),@(330,235,'Dry ridges / forest enclaves',180,185),@(470,430,'Orchard islands',350,425),@(500,580,'Brackish steps / locathah homes',420,580),@(245,510,'Foothill gardens',110,510))
        TerrainLabels=@(@('Low wooded ridges',270,165),@('Freshwater channels',425,350),@('Raised orchard islands',350,455),@('Brackish reeds / tidal reaches',385,600),@('Drowned marsh neck',700,350))
        LocationNotes=@('H3 Dawnmere occupies a raised inland island; H4 Bellwater stands near the fresh-to-brackish transition.','S041-S060: island farms, legal meeting places, trading steps, and household workshops.','S061-S070: margins, marsh paths, the continental neck, and seasonal exchange stops.','S071-S080: shared intercontinental sites are located at crossing approaches, not all within Avarra.','T08, T09, T10: Fen Lantern, Dawnmere, and Bellwater landings.','Halfling, gnome, goblinoid, water genasi, locathah, and minotaur communities follow different parts of the watershed.')
        TerrainNotes=@('Outline: broad western leaf, deeply cut southern mouths, eastern marsh projection toward The Vael.','Low northwest ridges divide drainage. Most of the continent is river plain rather than mountain.','Fresh rivers divide around stable gravel ridges and raised orchard islands.','Brackish water and tidal reeds occupy the southeast and southern mouths.','Stable dry ground explains permanent homes. Boats connect many places more cheaply than airships.','The Sedge Neck includes flooded sections and a warded path; its dry connection changes seasonally.')
    }
    Serevain=@{
        Name='Serevain'; Prefix=6
        Outline='250,90;400,60;550,110;680,80;820,160;910,280;930,450;840,600;710,710;530,680;380,730;240,640;130,500;100,340;160,210'
        Zones=@(@('Forest',110,190,270,425),@('Mountain',270,100,300,320),@('Snow',300,110,200,150),@('Upland',485,240,450,430),@('Blight',420,360,125,150),@('Upland',660,430,245,260))
        Rivers=@('385,190;420,295;460,380;590,465;740,595','385,190;270,250;170,370;140,500','460,380;360,510;310,665')
        Ridge='330,150;395,205;455,270;485,335'
        Hubs=@(@(395,220,'H5 Khar Dorum',440,195),@(690,490,'H6 Embercrown',690,455))
        Sites=@(@(210,205,'Salt Ladder / T11',100,155),@(455,400,'Cool cavern margins',350,390),@(285,355,'Escarpment villages',115,345),@(640,420,'Spring compact terraces',610,365),@(780,580,'Old volcanic ridges',690,600),@(435,100,'Northern estuary approach',410,60))
        TerrainLabels=@(@('Resonant Mountains / snow',265,135),@('Wet windward coast',125,370),@('Cool basalt caverns',350,415),@('Dry interior terraces',590,365),@('Cinder Uplands',650,560),@('Southern cultivated basins',350,640))
        LocationNotes=@('H5 Khar Dorum sits at a mountain lake outlet; H6 Embercrown occupies lower dry terraces.','S081-S100: mountain food plots, inhabited cavern margins, craft rooms, and water galleries.','S101-S120: upland spring communities, small schools, kilns, shrines, and orchard households.','T11 Salt Ladder links the northern approach to the interior; T12 and T13 serve the two hubs.','Orc civic communities and dragonborn houses retain different institutions while sharing spring access.','Dwarf, deep gnome, drow, and genasi households occupy different elevations and water systems.')
        TerrainNotes=@('Outline: broad northern shoulder and estuary, steep western coast, wide southern foot, volcanic eastern promontories.','Highest ground lies inland of the northwestern escarpment. Snow persists by elevation.','Rain reaches western slopes; the inland rain shadow supports dry grasslands and cultivated terraces.','Mountain runoff supplies lake outlets, foothill channels, and the spring compact country.','Cinder ridges are old volcanic ground, with localized warm seams and active vents.','Cool basalt cavern margins support inhabited underground routes; the violet map tint marks caverns, not evil or blight.')
    }
    Nacre=@{
        Name='The Nacre Crown'; Prefix=8
        Outline='450,50;650,80;790,160;850,290;800,450;720,540;750,680;610,710;550,590;630,460;570,330;400,300;280,360;170,400;230,300;250,200;360,125'
        Zones=@(@('Cloud',590,100,255,380),@('Mountain',690,120,170,430),@('Forest',520,180,210,270),@('Upland',290,100,340,240),@('Upland',610,480,140,200))
        Rivers=@('700,190;650,275;700,365;760,420','700,365;680,475;690,600')
        Ridge='730,170;765,250;750,335;735,430;690,525'
        Hubs=,@(710,345,'H7 Lumenreach',610,305)
        Sites=@(@(755,470,'Windward Mooring / T14',770,470),@(420,190,'Cliff garden households',275,155),@(660,245,'Cloud forest sites',415,235),@(735,575,'Lower shelf refuges',600,600),@(800,285,'Reef Window',820,255),@(650,115,'Exposed weather posts',530,75))
        TerrainLabels=@(@('Exposed northern headland',380,95),@('Sheltered interior gardens',330,200),@('Moist outer cloud forest',600,260),@('High eastern sea wall',760,370),@('Lower cliff shelves',610,580),@('Broken reef approaches',820,530))
        LocationNotes=@('H7 Lumenreach occupies a compact stable shelf. Its college and DFA hall do not imply a sprawling city.','S121-S140: receiving ledges, household gardens, weather stations, guest rooms, and field stores.','T14 Windward receives outside crews. T15 Lumenreach requires an island pilot transfer.','Tiefling scholarly households, air genasi civic families, tabaxi terraces, and gnome workshops have different local roots.','The western indentation is not a usable harbor; its lower walls and reefs are impassable to maintained shipping.','Small shelf communities explain why one landing or guesthouse can support an entire adventure.')
        TerrainNotes=@('Outline: crescent main island, convex eastern sea wall, deeply indented west, two exposed horns.','A high rock spine follows the eastern curve above reefs and sheer sea cliffs.','Moist outer slopes support cloud forest and water collection.','Sheltered inner shelves support gardens and short grass. Habitable level ground is scarce.','Short steep streams drain toward the outer cliffs; cisterns preserve supplies on the shelves.','Airship access follows isolated receiving ledges. The wireframe does not create a safe sea harbor.')
    }
}

function Draw-ContinentSheet([string]$Key,[bool]$Terrain) {
    $scene=$atlasScenes[$Key]
    $sheetKind=if($Terrain){'Terrain and biome wireframe'}else{'Location wireframe'}
    New-AtlasCanvas ($scene.Name+' | '+$sheetKind) 'Shared coastline across both sheets. New outline and regional placements are draft proposals.'
    for($gridX=50;$gridX -le 1050;$gridX+=100){$atlasGraphics.DrawLine($atlasFinePen,$gridX,180,$gridX,930)}
    for($gridY=180;$gridY -le 930;$gridY+=100){$atlasGraphics.DrawLine($atlasFinePen,50,$gridY,1050,$gridY)}
    $coastPoints=Convert-AtlasPoints $scene.Outline 50 180 1
    $landBrush=[System.Drawing.SolidBrush]::new([System.Drawing.ColorTranslator]::FromHtml($atlasColors.Land))
    $atlasGraphics.FillPolygon($landBrush,$coastPoints)
    $landBrush.Dispose()
    $coastPath=[System.Drawing.Drawing2D.GraphicsPath]::new()
    $coastPath.AddPolygon($coastPoints)
    $savedState=$atlasGraphics.Save()
    $atlasGraphics.SetClip($coastPath)
    if($Terrain){
        foreach($zone in $scene.Zones){
            $zoneBrush=[System.Drawing.SolidBrush]::new([System.Drawing.ColorTranslator]::FromHtml($atlasColors[$zone[0]]))
            $atlasGraphics.FillEllipse($zoneBrush,50+[int]$zone[1],180+[int]$zone[2],[int]$zone[3],[int]$zone[4])
            $zoneBrush.Dispose()
        }
        $ridgePoints=Convert-AtlasPoints $scene.Ridge 50 180 1
        $atlasGraphics.DrawLines($atlasRidgePen,$ridgePoints)
        foreach($ridgePoint in $ridgePoints){
            $triangle=[System.Drawing.PointF[]]@([System.Drawing.PointF]::new($ridgePoint.X-14,$ridgePoint.Y+12),[System.Drawing.PointF]::new($ridgePoint.X,$ridgePoint.Y-15),[System.Drawing.PointF]::new($ridgePoint.X+14,$ridgePoint.Y+12))
            $atlasGraphics.DrawLines($atlasRidgePen,$triangle)
            $atlasGraphics.DrawEllipse($atlasFinePen,$ridgePoint.X-32,$ridgePoint.Y-23,64,46)
            $atlasGraphics.DrawEllipse($atlasFinePen,$ridgePoint.X-45,$ridgePoint.Y-34,90,68)
        }
    }
    foreach($river in $scene.Rivers){$atlasGraphics.DrawLines($atlasRiverPen,(Convert-AtlasPoints $river 50 180 1))}
    $atlasGraphics.Restore($savedState)
    $atlasGraphics.DrawPolygon($atlasCoastPen,$coastPoints)
    $coastPath.Dispose()
    if($Terrain){
        foreach($label in $scene.TerrainLabels){Write-AtlasLabel $label[0] (50+$label[1]) (180+$label[2]) 230 46}
        Write-AtlasSidebar 'Landform and climate' $scene.TerrainNotes
        $legendX=60
        foreach($legendItem in @(@('Snow','snow / glacial'),@('Mountain','high ground'),@('Forest','forest'),@('Wetland','wetland'),@('Upland','dry / garden shelf'),@('Cloud','cloud / cavern'))){
            $legendBrush=[System.Drawing.SolidBrush]::new([System.Drawing.ColorTranslator]::FromHtml($atlasColors[$legendItem[0]]))
            $atlasGraphics.FillRectangle($legendBrush,$legendX,990,22,18)
            $atlasGraphics.DrawString($legendItem[1],$atlasSmallFont,$atlasBrush,$legendX+29,987)
            $legendBrush.Dispose();$legendX+=250
        }
    }else{
        $hubChain=[System.Collections.Generic.List[System.Drawing.PointF]]::new()
        foreach($hub in $scene.Hubs){$hubChain.Add([System.Drawing.PointF]::new(50+[float]$hub[0],180+[float]$hub[1]))}
        if($hubChain.Count -gt 1){$atlasGraphics.DrawLines($atlasRoadPen,$hubChain.ToArray())}
        foreach($site in $scene.Sites){
            $siteX=50+[float]$site[0];$siteY=180+[float]$site[1]
            $atlasGraphics.DrawEllipse($atlasCoastPen,$siteX-5,$siteY-5,10,10)
            $labelX=50+[float]$site[3];$labelY=180+[float]$site[4]
            $atlasGraphics.DrawLine($atlasFinePen,$siteX,$siteY,$labelX,$labelY+12)
            Write-AtlasLabel $site[2] $labelX $labelY 225 45
        }
        foreach($hub in $scene.Hubs){
            $hubX=50+[float]$hub[0];$hubY=180+[float]$hub[1]
            $atlasGraphics.FillRectangle($atlasBrush,$hubX-6,$hubY-6,12,12)
            Write-AtlasLabel $hub[2] (50+$hub[3]) (180+$hub[4]) 225 46
        }
        Write-AtlasSidebar 'Locations and culture' $scene.LocationNotes
        $atlasGraphics.DrawString('Square: hub   Circle: anchor or small landing   Blue: river   Dashed: indicative connection',$atlasTextFont,$atlasBrush,55,982)
    }
    $sheetNumber=if($Terrain){$scene.Prefix+1}else{$scene.Prefix}
    $suffix=if($Terrain){'terrain'}else{'locations'}
    Save-AtlasCanvas ('{0:d2}-{1}-{2}.png' -f $sheetNumber,$Key.ToLower(),$suffix)
}

New-AtlasCanvas 'Severed Valleys | World relationship wireframe' 'Four proposed landmasses. West and south are relative to The Vael; coastlines and intervening distances remain schematic.'
$worldPlacements=@(@('Avarra',60,360,0.34),@('Vael',450,170,0.55),@('Serevain',420,650,0.44),@('Nacre',1090,315,0.40))
foreach($placement in $worldPlacements){
    $scene=$atlasScenes[$placement[0]]
    $worldPoints=Convert-AtlasPoints $scene.Outline $placement[1] $placement[2] $placement[3]
    $worldLandBrush=[System.Drawing.SolidBrush]::new([System.Drawing.ColorTranslator]::FromHtml('#e4ece7'))
    $atlasGraphics.FillPolygon($worldLandBrush,$worldPoints);$worldLandBrush.Dispose()
    $atlasGraphics.DrawPolygon($atlasCoastPen,$worldPoints)
    foreach($river in $scene.Rivers){$atlasGraphics.DrawLines($atlasRiverPen,(Convert-AtlasPoints $river $placement[1] $placement[2] $placement[3]))}
    $atlasGraphics.DrawLines($atlasRidgePen,(Convert-AtlasPoints $scene.Ridge $placement[1] $placement[2] $placement[3]))
}
Write-AtlasLabel 'AVARRA' 110 350 250 30
Write-AtlasLabel 'THE VAEL' 600 170 250 30
Write-AtlasLabel 'SEREVAIN' 535 950 250 30
Write-AtlasLabel 'THE NACRE CROWN' 1190 330 300 30
Write-AtlasLabel 'Wetland continent / eastern marsh neck' 55 645 345 55
Write-AtlasLabel 'Existing alpine and basin regions' 505 605 330 45
Write-AtlasLabel 'Mountains, dry uplands, volcanic east' 775 875 360 50
Write-AtlasLabel 'Island shelves / airship access' 1195 610 335 55
$atlasGraphics.DrawLine($atlasRoadPen,385,491,520,480)
Write-AtlasLabel 'Sedge Neck / warded marsh path' 245 530 270 50
$atlasGraphics.DrawLine($atlasRoadPen,875,560,780,700)
Write-AtlasLabel 'Beyond Harrowed country / estuary crossing' 850 690 310 65
$atlasGraphics.DrawLine($atlasRoadPen,905,330,1220,430)
Write-AtlasLabel 'Airship crossing' 985 325 200 40
$atlasGraphics.DrawLine($atlasRoadPen,820,870,1370,590)
Write-AtlasLabel 'Southern island passage' 1100 775 270 40
$atlasGraphics.DrawString('Ridges indicate high ground; blue lines indicate drainage. Outlines are planning shapes, not a complete global atlas.',$atlasTextFont,$atlasBrush,45,1010)
Save-AtlasCanvas '01-world.png'

foreach($continentKey in @('Vael','Avarra','Serevain','Nacre')){
    Draw-ContinentSheet $continentKey $false
    Draw-ContinentSheet $continentKey $true
}

New-AtlasCanvas 'Severed Valleys | Airship destination route chart' 'Sixteen destinations: seven hub landings and nine stops outside the hubs. Eighteen passages; see the draft for each adventure itinerary.'
$routeNodes=@{
    T01=@(600,210,"Eagle's Nest");T02=@(600,340,'Talon Cloudhook');T03=@(790,340,'Meadow Windpost');T04=@(790,510,'Quiet Vigil');
    T05=@(220,510,'Reedhook');T06=@(220,210,'Lantern Chain');T07=@(420,210,'Ilyrath');T16=@(220,360,'Ada-Rell Mast');
    T08=@(160,730,'Fen Lantern');T09=@(365,730,'Dawnmere');T10=@(570,850,'Bellwater');
    T11=@(930,850,'Salt Ladder');T12=@(1140,730,'Khar Dorum');T13=@(1370,850,'Embercrown');
    T14=@(1160,340,'Windward');T15=@(1400,340,'Lumenreach')
}
$routeEdges=@(@('R01','T01','T02'),@('R02','T02','T03'),@('R03','T03','T04'),@('R04','T01','T07'),@('R05','T02','T06'),@('R06','T06','T16'),@('R07','T16','T05'),@('R08','T05','T04'),@('R09','T07','T08'),@('R10','T08','T09'),@('R11','T09','T10'),@('R12','T04','T11'),@('R13','T11','T12'),@('R14','T12','T13'),@('R15','T11','T13'),@('R16','T01','T14'),@('R17','T14','T15'),@('R18','T13','T14'))
foreach($edge in $routeEdges){
    $nodeA=$routeNodes[$edge[1]];$nodeB=$routeNodes[$edge[2]]
    $atlasGraphics.DrawLine($atlasRoadPen,[float]$nodeA[0],[float]$nodeA[1],[float]$nodeB[0],[float]$nodeB[1])
    $edgeX=([float]$nodeA[0]+[float]$nodeB[0])/2;$edgeY=([float]$nodeA[1]+[float]$nodeB[1])/2
    $routeLabelY=if($edge[0] -in @('R02','R04')){$edgeY-54}else{$edgeY-12}
    Write-AtlasLabel $edge[0] ($edgeX-18) $routeLabelY 50 27
}
$hubTerminals=@('T01','T07','T09','T10','T12','T13','T15')
foreach($terminalCode in $routeNodes.Keys){
    $routeNode=$routeNodes[$terminalCode];$nodeX=[float]$routeNode[0];$nodeY=[float]$routeNode[1]
    $nodeRect=[System.Drawing.RectangleF]::new($nodeX-82,$nodeY-29,164,58)
    $nodeFill=[System.Drawing.SolidBrush]::new([System.Drawing.ColorTranslator]::FromHtml('#f7fafb'))
    $atlasGraphics.FillRectangle($nodeFill,$nodeRect);$nodeFill.Dispose()
    if($hubTerminals -contains $terminalCode){$atlasGraphics.DrawRectangle($atlasCoastPen,$nodeX-82,$nodeY-29,164,58)}else{$atlasGraphics.DrawEllipse($atlasCoastPen,$nodeX-82,$nodeY-29,164,58)}
    $format=[System.Drawing.StringFormat]::new();$format.Alignment=[System.Drawing.StringAlignment]::Center;$format.LineAlignment=[System.Drawing.StringAlignment]::Center
    $atlasGraphics.DrawString(($terminalCode+"`n"+$routeNode[2]),$atlasLabelFont,$atlasBrush,$nodeRect,$format);$format.Dispose()
}
Write-AtlasLabel 'THE VAEL' 60 153 200 25
Write-AtlasLabel 'AVARRA' 60 630 200 30
Write-AtlasLabel 'SEREVAIN' 1030 630 200 30
Write-AtlasLabel 'THE NACRE CROWN' 1130 230 300 30
$atlasGraphics.DrawString('Rectangle: hub landing    Oval: landing outside a hub    Route availability belongs to the selected adventure.',$atlasTextFont,$atlasBrush,45,985)
$atlasGraphics.DrawString('Existing distant regions remain hundreds of miles apart. Shared chart position does not imply adjacency.',$atlasTextFont,$atlasBrush,45,1018)
Save-AtlasCanvas '10-airship-routes.png'

$contactBitmap=[System.Drawing.Bitmap]::new(1600,1200)
$contactGraphics=[System.Drawing.Graphics]::FromImage($contactBitmap)
$contactGraphics.Clear([System.Drawing.Color]::White)
$contactGraphics.InterpolationMode=[System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
$imageFiles=Get-ChildItem -LiteralPath $atlasOutput -Filter '*.png' -File | Where-Object {$_.Name -match '^\d\d-'} | Sort-Object Name
for($imageIndex=0;$imageIndex -lt $imageFiles.Count;$imageIndex++){
    $thumbnail=[System.Drawing.Image]::FromFile($imageFiles[$imageIndex].FullName)
    $thumbX=($imageIndex%4)*400;$thumbY=[Math]::Floor($imageIndex/4)*400
    $contactGraphics.DrawImage($thumbnail,[int]$thumbX,[int]$thumbY,400,275)
    $contactGraphics.DrawString($imageFiles[$imageIndex].BaseName,$atlasSmallFont,$atlasBrush,[float]($thumbX+10),[float]($thumbY+282))
    $thumbnail.Dispose()
}
$contactBitmap.Save((Join-Path $atlasOutput 'contact-sheet.jpg'),[System.Drawing.Imaging.ImageFormat]::Jpeg)
$contactGraphics.Dispose();$contactBitmap.Dispose()
$imageFiles | Select-Object Name,Length
