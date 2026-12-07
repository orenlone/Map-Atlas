"""Reconcile the current playable atlas; no rendering, network or catalog writes.

Run with the Map-App virtual environment (Shapely). Existing IDs are retained.
The embedded map specifications are data consumed by the generic Map App.
"""
from __future__ import annotations

import copy
import hashlib
import json
import math
import re
from pathlib import Path

from shapely.geometry import LineString, Point, Polygon
from shapely.ops import nearest_points

ROOT = Path(__file__).resolve().parents[1]
DATE = '2026-12-03'


def read(name):
    return json.loads((ROOT / name).read_text(encoding='utf-8'))


def write(name, value):
    (ROOT / name).write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def polygons(shape):
    if shape.is_empty:
        return []
    if shape.geom_type == 'Polygon':
        return [shape]
    return [part for part in shape.geoms if part.geom_type == 'Polygon' and part.area > 1e-6]


def coords(ring):
    return [[round(x, 6), round(y, 6)] for x, y in list(ring.coords)[:-1]]


def on_land(point, land, inset=0.05):
    p = Point(point)
    if land.buffer(1e-5).covers(p):
        return [float(p.x), float(p.y)]
    p = nearest_points(land.buffer(-inset), p)[0]
    return [round(p.x, 6), round(p.y, 6)]


def repair_line(points, land):
    """Keep the original course, bringing erroneous offshore points landward."""
    fixed = [on_land(p, land) for p in points]
    line = LineString(fixed)
    if land.buffer(1e-5).covers(line):
        return fixed
    # Route along an inset coast where a chord crosses a bay.
    result = [fixed[0]]
    for end in fixed[1:]:
        start = result[-1]
        if land.buffer(1e-5).covers(LineString([start, end])):
            result.append(end)
            continue
        coast = land.buffer(-0.05).exterior
        a, b = coast.project(Point(start)), coast.project(Point(end))
        options = []
        for direction in [1, -1]:
            distance = (b-a) % coast.length if direction == 1 else (a-b) % coast.length
            samples = [coast.interpolate((a + direction*distance*i/40) % coast.length) for i in range(41)]
            path = [start] + [[p.x, p.y] for p in samples] + [end]
            if land.buffer(1e-5).covers(LineString(path)):
                options.append(path)
        if not options:
            raise ValueError('Cannot repair a route without leaving its landmass.')
        result.extend(min(options, key=lambda p: LineString(p).length)[1:])
    return [[round(x, 6), round(y, 6)] for x, y in result]


def clipped_regions(regions, land):
    result = []
    for region in regions:
        shape = Polygon(region['points'], region.get('holes', []))
        if land.buffer(1e-5).covers(shape):
            result.append(copy.deepcopy(region))
            continue
        for index, part in enumerate(polygons(shape.intersection(land))):
            record = copy.deepcopy(region)
            record['points'] = coords(part.exterior)
            if part.interiors:
                record['holes'] = [coords(ring) for ring in part.interiors]
            else:
                record.pop('holes', None)
            if index:
                record['part'] = index + 1
            result.append(record)
    return result


def physical_sentence(description):
    return re.split(r'(?<=[.!?])\s+', description, maxsplit=1)[0]


def main():
    vael = read('geography/layouts/The_Vael_Continent_Layout.json')
    other = read('geography/layouts/Other_Continents_Layout.json')
    lands = {'the-vael': vael, **{('the-nacre-crown' if d['key'] == 'nacre' else d['key']): d for d in other['continents']}}
    # The earlier trial already encoded the owner's amendment. Adopt and maintain
    # its geometry here, rather than leaving an app-output folder as authority.
    avarra = lands['avarra']
    if 'map_specification' not in avarra:
        trial = ROOT.parent / 'Map-App/outputs/map-jobs/job-2617f2227841935387b1ff44/job.json'
        spec = json.loads(trial.read_text(encoding='utf-8'))['spec']
        avarra['map_specification'] = spec
    a_spec = avarra['map_specification']
    if not any(f['id']=='fen_access_track' for f in a_spec['geometry']['features']):
        a_spec['geometry']['features'].append({'id':'fen_access_track','kind':'path','width':0.9,'description':'Short dry-land connection between Fen Lantern and the eastern hill track; not a boat transfer.','geometry':{'type':'polyline','points':[[950,395],[940,402]]}})
        a_spec['geometry']['connections'].append({'id':'access_fen_track','from':'fen_lantern','to':'ruins','via':'fen_access_track','kind':'access','directed':False})
        a_spec['geometry']['constraints'].append({'type':'connected','a':'fen_lantern','b':'cave'})
    def native(points):
        return [[round(x-100, 6), round(y-25, 6)] for x, y in points]
    avarra['regions'] = []
    for f in a_spec['geometry']['features']:
        if f['kind'] not in ['biome', 'terrain'] or f['id'].startswith('register_'):
            continue
        profile = f['profile_id']
        avarra['regions'].append({'kind': {'forest':'Forest','wetland':'Wetland','plain':'Upland','coastal_woodland_hills':'Coastal woodland hills'}[profile], 'profile_id':profile, 'color':{'forest':'#b0c5ac','wetland':'#a8cfc1','plain':'#ddcca7','coastal_woodland_hills':'#b5bd86'}[profile], 'points':native(f['geometry']['outer']), 'holes':[native(r) for r in f['geometry'].get('holes',[])]})
    avarra['rivers'] = [native(f['geometry']['points']) for f in a_spec['geometry']['features'] if f['kind'] == 'river']
    avarra['paths'] = [{'id':f['id'],'points':native(f['geometry']['points'])} for f in a_spec['geometry']['features'] if f['kind'] == 'path']
    avarra['water_regions'] = [{'points':native(f['geometry']['outer']),'holes':[native(r) for r in f['geometry'].get('holes',[])]} for f in a_spec['geometry']['features'] if f['kind'] == 'water']
    avarra['amendment_status'] = 'Reconciled into current playable schematic geometry, 2026-12-03.'
    avarra['notes'] = [
        'Broad western leaf, central river islands, and an eastern partly drowned Sedge Neck toward The Vael.',
        'Low northwest ridges divide drainage; most country is river plain, not alpine mountain.',
        'Central freshwater channels divide and rejoin around raised gravel/orchard islands.',
        'Southern and western low reaches retain brackish reeds; the southeast is connected wild coastal woodland hills.',
        'Cave, ruins, bone yard and cemetery use continuous overland tracks without routine boat transfers.',
        'Boats are ordinary lowland transport; the Sedge Neck warded path is seasonal and has boat/airship alternatives.'
    ]
    amended_sites = {'cave':('A-SE-CAVE','Cave entrance'), 'ruins':('A-SE-RUINS','Ruins'), 'bone_yard':('A-SE-BONES','Bone yard'), 'cemetery':('A-SE-CEMETERY','Cemetery')}
    avarra['sites'] = [s for s in avarra['sites'] if s.get('id') not in [v[0] for v in amended_sites.values()]]
    for f in a_spec['geometry']['features']:
        if f['id'] in amended_sites:
            sid, name = amended_sites[f['id']]
            avarra['sites'].append({'id':sid,'name':name,'position':native([f['geometry']['position']])[0], 'description':f['description'],'access':'overland foot track','register_scope':'descriptive terrain site; not another S-series settlement'})

    # Remove excluded private adventure labels while retaining world topography.
    vael['sites'] = [s for s in vael['sites'] if not re.search(r'\bVey\b', str(s), re.I)]
    old_anchors = vael['eastern_district']['regional_anchors']
    for old, new in [('Vey 1A','Western service terrace'),('Vey 1B','Eastern service terrace')]:
        if old in old_anchors:
            old_anchors[new] = old_anchors.pop(old)
    vael['authority'] = 'Current playable schematic geography; owner-confirmed relative regional relationships, reconciled 2026-12-03. Coordinates are planning units, not measured miles.'
    # Define the source lake already required by Khar Dorum's lore.
    serevain = lands['serevain']
    lake = [[round(400+45*math.cos(i*math.tau/40),6),round(190+25*math.sin(i*math.tau/40),6)] for i in range(40)]
    serevain['water_regions'] = [{'id':'khar_dorum_source_lake','name':'Khar Dorum source lake','points':lake,'holes':[]}]
    serevain['rivers'][0] = [[415,140],[400,165],[400,190],[400,215],[390,250],[310,350],[220,500],[140,500]]
    for region in serevain['regions']:
        if region['points'][0][0] >= 660 and region['points'][0][1] >= 430:
            region['kind'] = 'Volcanic upland'
    nacre = lands['the-nacre-crown']
    nacre['rivers'] = [[[730,185],[760,210],[805,245]],[[745,335],[770,365],[800,410]],[[720,510],[725,550],[730,600]]]
    nacre['water_management'] = 'Short streams descend from the high spine toward the outer sea cliffs; sheltered shelves use roof/mist capture and cisterns. No maintained sea harbor.'
    for region in nacre['regions']:
        if region['kind'] == 'Cloud':
            region['kind'] = 'Cloud forest'
    for key, d in lands.items():
        land = Polygon(d['coastline'])
        d['land_key'] = key
        d['coordinate_units'] = 'schematic'
        d['geographic_status'] = 'current playable atlas geometry'
        d['regions'] = clipped_regions(d['regions'], land)
        for category in ['rivers', 'roads', 'ridges']:
            for index, line in enumerate(d.get(category, [])):
                if isinstance(line, dict):
                    line['points'] = repair_line(line['points'], land)
                else:
                    d[category][index] = repair_line(line, land)
        # Near-shore river tails reach a real shore rather than ending in dry ground.
        for river in d.get('rivers', []):
            points = river['points'] if isinstance(river,dict) else river
            end=Point(points[-1])
            epsilon=max(land.bounds[2]-land.bounds[0],land.bounds[3]-land.bounds[1])*0.0001
            while len(points)>2 and end.distance(Point(points[-2]))<epsilon and end.distance(land.boundary)<epsilon:
                points.pop(-2)
            other_lines=[LineString(r['points'] if isinstance(r,dict) else r) for r in d.get('rivers',[]) if r is not river]
            if end.distance(land.boundary)>1e-5 and not any(end.distance(line)<1e-5 for line in other_lines):
                mouth=nearest_points(land.boundary,end)[0]
                if end.distance(mouth) < max(land.bounds[2]-land.bounds[0],land.bounds[3]-land.bounds[1])*0.08:
                    candidate=points+[[round(mouth.x,6),round(mouth.y,6)]]
                    if land.buffer(1e-5).covers(LineString(candidate)):points[:]=candidate
        for item in d.get('hubs', []) + d.get('sites', []):
            if isinstance(item,dict):
                item['position'] = on_land(item['position'], land)
        if key == 'the-vael':
            for item in d['sites']:
                if isinstance(item,list):
                    item[2:4] = on_land(item[2:4], land)
        for region in d['regions']:
            label=region.get('name',region.get('kind',''))
            region['description']={
                'Harrowed scar':'Localized eastern necrotic disturbance in this small supplied patch only: pallid ground, sickened scrub and damaged roots. Do not spread it to the rest of The Vael.',
                'Cavern margins':'Cool inhabited basalt lava-tube/fracture caves beneath living surface hills. Show small access points and ordinary vegetation; this is not a purple blighted surface.',
                'Volcanic upland':'Old basalt/volcanic ridges and dry scrub/grass uplands, with localized warm seams only; not an enormous active volcanic wasteland.',
                'Cloud forest':'Wild moist maritime upland woodland with layered canopy, fern and moss groundcover, interrupted by rock and accessible shelves.',
                'Upland':'Sheltered meadow, grass, scrub and rocky open ground; small household gardens do not become extensive gridded farmland.' if key=='the-nacre-crown' else 'Drier rolling upland and raised ground among the supplied neighboring terrain.',
            }.get(label,label+'; use its supplied boundaries and ordinary physical terrain.')

    register = read('locations/location_register.json')
    # Stable IDs denote identity, never an automatic land assignment.
    reassigned = {'S075':'serevain','S076':'serevain','S077':'serevain','S078':'the-vael','S079':'serevain','S080':'serevain'}
    vael_pos = [(62.73,36.36),(65.18,40.8),(61.4,37.9),(64.6,41.5),(62.5,36.2),(61.7,34.5),(61.5,33.9),(63,34),(62.3,35.5),(63.4,38.8),(64.4,40.5),(68,42),(67.8,42.5),(62,33.2),(65,41.4),(64.8,41.8),(66.4,40.4),(66.6,40.6),(65.5,43.2),(64.2,36.5),(82.8,30.2),(27,28.4),(25.4,29),(33,43),(34,47),(23,27),(26.8,25),(21.5,28.4),(25,51),(31,47),(80,32),(29,25),(32,62),(31,63),(28,59),(81,32.2),(82,31.6),(84,29.5),(81.5,29),(85,28.8)]
    avarra_pos = [(510,390),(470,430),(630,480),(485,315),(480,420),(510,440),(460,420),(500,470),(535,455),(475,345),(490,402.5),(500,305),(460,375),(675,320),(355,355),(320,255),(500,400),(445,505),(550,365),(640,335),(850,370),(900,385),(560,530),(780,365),(515,555),(245,510),(820,370),(470,440),(330,235),(940,385),(945,385),(930,385),(910,375),(885,405)]
    serevain_pos = [(390,270),(350,240),(410,290),(440,360),(390,225),(360,340),(410,260),(450,345),(445,365),(435,350),(455,385),(460,400),(360,260),(460,330),(480,280),(465,375),(470,410),(485,385),(430,170),(420,210),(640,420),(680,480),(650,440),(720,450),(730,510),(650,520),(780,580),(670,500),(750,550),(620,460),(630,540),(700,530),(660,470),(710,490),(730,470),(760,520),(675,545),(790,585),(650,400),(720,540)]
    nacre_pos = [(755,470),(740,450),(600,260),(650,115),(790,250),(705,340),(650,390),(720,360),(660,245),(680,335),(800,285),(740,470),(700,370),(660,260),(700,510),(720,335),(720,550),(670,355),(700,365),(715,350)]
    positions = {**{f'S{i+1:03}':p for i,p in enumerate(vael_pos)},**{f'S{i+41:03}':p for i,p in enumerate(avarra_pos)},**{f'S{i+81:03}':p for i,p in enumerate(serevain_pos)},**{f'S{i+121:03}':p for i,p in enumerate(nacre_pos)},'S075':(210,205),'S076':(225,170),'S077':(240,230),'S078':(88,37.5),'S079':(700,480),'S080':(250,215)}
    hub_info = {'H1':('the-vael',[62.17,34.54]),'H2':('the-vael',[83,30]),'H3':('avarra',[490,320]),'H4':('avarra',[630,480]),'H5':('serevain',[395,220]),'H6':('serevain',[690,490]),'H7':('the-nacre-crown',[710,345])}
    for hub in register['hubs']:
        key,p = hub_info[hub['id']]
        hub.update(land_key=key,map_position=on_land(p,Polygon(lands[key]['coastline'])))
    for item in register['small_places']:
        sid=item['id'];key=reassigned.get(sid,item['land_key']);item['land_key']=key
        item['map_position']=on_land(positions[sid],Polygon(lands[key]['coastline']))
        item['placement_status']='current schematic campaign anchor; not a surveyed building footprint'
        item['render_description']=physical_sentence(item['description'])
        if key=='avarra':anchor='H3' if int(sid[1:])<53 else 'H4' if int(sid[1:])<61 or int(sid[1:]) in [63,65,68] else 'S061'
        elif key=='serevain':anchor='T11' if sid in ['S075','S076','S077','S080'] else 'H5' if int(sid[1:])<101 else 'H6'
        elif key=='the-nacre-crown':anchor='S121' if int(sid[1:]) in [121,122,124,125,131,132,135,137] else 'H7'
        else:anchor='S001' if int(sid[1:])<=20 else 'H2' if int(sid[1:]) in [21,31,36,37,38,39,40] else 'S024' if int(sid[1:]) in [24,25,29,30] else 'S033' if int(sid[1:]) in [33,34,35] else 'S022' if int(sid[1:]) in [22,23,26,27,28,32] else 'H2'
        water = bool(re.search(r'barge|submerged|underwater|ferry|floating',item['render_description'],re.I))
        item['access']={'anchor_id':anchor,'mode':'boat / bankside access' if water else 'local path / settlement approach','notes':'A campaign connection to the named anchor; precise local obstacles and adventure events remain in the site description.'}
        if sid=='S079':item['access']['anchor_id']='H6'
        if re.search(r'cave|cavern|underground|subterranean|shaft|water chamber|dry chamber',item['render_description'],re.I):
            item['vertical_domain']='subterranean or rock-cut access'
            item['render_description']='Mark a discreet access point for this underground/rock-cut site, not a large exposed structure. '+item['render_description']
        if sid==anchor:item['access']['anchor_id']='H4' if sid=='S061' else 'H7' if sid=='S121' else 'H1'
        if sid=='S071':item['secondary_positions']=[{'land_key':'the-vael','map_position':[11,41],'role':'paired shelter on the opposite shore'}]
    # Resolve the formerly unspecified inter-land service sites in their own text.
    refinements={
        'S076':('One tide keeper\'s hut watches the estuary beyond the Harrowed corridor.','One tide keeper\'s hut watches the Serevain-side northern estuary beyond the Harrowed corridor.'),
        'S077':('A two-stall market on the southern approach','A two-stall market on Serevain\'s northern Salt Ladder approach'),
        'S078':('One weatherproof tent stands at a mainland island departure point','One weatherproof tent stands at The Vael\'s eastern mainland departure point for the Nacre Crown'),
        'S079':('A small stone locker beside a long-range landing','A small stone locker beside Embercrown\'s long-range landing in Serevain'),
        'S080':('A roofed table and a rain cistern mark neutral ground','A roofed table and a rain cistern near Salt Ladder in northern Serevain mark neutral ground'),
    }
    plan_path=ROOT/'sources/shared/world-plan.md';plan=plan_path.read_text(encoding='utf-8')
    for item in register['small_places']:
        if item['id'] in refinements:
            old,new=refinements[item['id']];item['description']=item['description'].replace(old,new);plan=plan.replace(old,new);item['render_description']=physical_sentence(item['description'])
    plan=plan.replace('World descriptions, cultures and sites','World descriptions, cultures and sites')
    duplicate='[The Vael local regional geography](../the-vael/regional-geography.md).'
    first=plan.find(duplicate)
    if first>=0:plan=plan[:first+len(duplicate)]+plan[first+len(duplicate):].replace(duplicate,'')
    notice='The S-series number ranges preserve source identity, not exclusive land ownership. Current `land_key`, schematic positions and access records in the location register govern placement. S075–S077 and S079–S080 are on Serevain; S078 is on The Vael; S071 also has a paired shelter on The Vael. All 140 IDs are retained. The four southeastern Avarra terrain sites are additional descriptive map features, not newly counted S-series settlements.'
    if notice not in plan:plan=plan.replace('## 1 Named lands and biomes',notice+'\n\n## 1 Named lands and biomes',1)
    plan_path.write_text(plan,encoding='utf-8')
    lines=plan.splitlines()
    for collection in ['small_places','hubs','terminals','routes']:
        for item in register[collection]:
            sid=item['id'];hits=[]
            for i,line in enumerate(lines):
                clean=line.replace('**','').replace('’',"'")
                name=item.get('name','').replace('’',"'")
                if re.match(r'^\|\s*'+re.escape(sid)+r'\b',clean) or (sid.startswith('S') and re.match(r'^'+re.escape(sid)+r'\b',clean)) or (sid.startswith('S') and re.match(r'^\d+\.\s+',clean) and name in clean):hits.append(i+1)
            if hits:item['source_line']=hits[0]
    register['source_sha256']=hashlib.sha256(plan_path.read_bytes()).hexdigest()
    register['notes']='Current geographic assignments and schematic campaign anchors, reconciled 2026-12-03. IDs/ranges preserve identity, not automatic land ownership. H/T/S/R namespaces remain separate from historical image marker codes.'
    register['coordinate_units']='schematic; use the named continent layout, not render pixels or measured miles'
    register['reconciled_at']=DATE
    register['ground_routes']=[{'id':'G01','from':'S073','to':'S071','destination_component':'secondary_positions[0]','mode':'warded marsh path','lands':['avarra','the-vael'],'availability':'Seasonal Sedge Neck passage; boats or airships provide alternatives when flooded.'},{'id':'G02','from':'H1','to':'S001','mode':'mountain through-road','lands':['the-vael']},{'id':'G03','from':'H5','to':'H6','mode':'mountain and terrace road','lands':['serevain']},{'id':'G04','from':'S121','to':'H7','mode':'local shelf path / island pilot transfer','lands':['the-nacre-crown']}]
    register['water_routes']=[{'id':'W01','from':'H3','to':'H4','mode':'river boat','lands':['avarra'],'availability':'Ordinary waterland freight; local flood conditions apply.'},{'id':'W02','from':'S070','to':'S071','destination_component':'secondary_positions[0]','mode':'shallow-channel boat transfer','lands':['avarra','the-vael'],'availability':'Alternative to an unsafe seasonal Sedge Neck path. No implied Nacre harbor.'}]
    register['ground_routes'] += [{'id':'G05','from':'T11','to':'H5','mode':'escarpment stair and mountain road','lands':['serevain']},{'id':'G06','from':'T11','to':'H6','mode':'lower escarpment and terrace road','lands':['serevain']},{'id':'G07','from':'S061','to':'A-SE-RUINS','mode':'overland hill track','lands':['avarra']},{'id':'G08','from':'A-SE-RUINS','to':'A-SE-CAVE','mode':'overland hill track','lands':['avarra']},{'id':'G09','from':'A-SE-CAVE','to':'A-SE-BONES','mode':'overland hill track','lands':['avarra']},{'id':'G10','from':'A-SE-BONES','to':'A-SE-CEMETERY','mode':'overland hill track','lands':['avarra']}]
    register['water_routes'].append({'id':'W03','from':'S061','to':'H4','mode':'coastal and river boat','lands':['avarra'],'availability':'Ordinary shallow-draft transport around the coast into the principal river; the four hill sites also have independent overland access.'})
    identities={x['id']:x for x in register['small_places']+register['hubs']}
    for terminal in register['terminals']:
        ref=re.search(r'\b[HS]\d+\b',terminal['location_reference']).group()
        terminal['land_key']=identities[ref]['land_key'];terminal['map_position']=identities[ref]['map_position'];identities[terminal['id']]=terminal
    for route in register['routes']:
        fr,to=re.findall(r'\bT\d+\b',route['cells'][0]);route.update(from_terminal_id=fr,to_terminal_id=to,mode='airship')

    # Embed generic renderer-ready data. There is still no named-map switch in the app.
    profile_for={'Forest':'forest','Wetland':'wetland','Upland':'plain','Mountain':'rock','Snow':'snow','Cavern margins':'plain','Volcanic upland':'rock','Cloud forest':'forest','Coastal woodland hills':'forest'}
    for key,d in lands.items():
        if key=='avarra':spec=copy.deepcopy(a_spec)
        else:
            scale=8 if key=='the-vael' else 1;offset=[200,80] if key=='the-vael' else [100,25]
            def tr(points):return [[round(x*scale+offset[0],6),round(y*scale+offset[1],6)] for x,y in points]
            features=[{'id':'landmass','kind':'land','profile_id':'plain','description':'Current full continent outline; keep water beyond every coast.','geometry':{'type':'polygon','outer':tr(d['coastline'])}}]
            for i,region in enumerate(d['regions']):
                label=region.get('kind',region.get('name','Terrain'));prof=profile_for.get(label,'snow' if 'alpine' in label else 'wetland' if any(x in label.lower() for x in ['wet','march','mistwater']) else 'forest' if any(x in label.lower() for x in ['forest','wood','valley']) else 'plain')
                features.append({'id':f'region_{i}','kind':'biome' if prof in ['forest','wetland'] else 'terrain','profile_id':prof,'description':region.get('description',label)+' Retain its supplied land boundaries.','geometry':{'type':'polygon','outer':tr(region['points']),'holes':[tr(r) for r in region.get('holes',[])]}})
            for i,region in enumerate(d.get('water_regions',[])):
                features.append({'id':f'lake_{i}','kind':'water','profile_id':'water','description':region.get('name','Mapped water body'),'geometry':{'type':'polygon','outer':tr(region['points']),'holes':[tr(r) for r in region.get('holes',[])]}})
            for category,kind in [('ridges','ridge'),('rivers','river'),('roads','road')]:
                for i,r in enumerate(d.get(category,[])):
                    points=r['points'] if isinstance(r,dict) else r
                    features.append({'id':f'{kind}_{i}','kind':kind,'description':r.get('name',kind) if isinstance(r,dict) else kind,'geometry':{'type':'polyline','points':tr(points)}})
            # Do not falsely declare an unexplained line crossing. These are specified
            # local bridges/fords or hydrologic confluences at the actual intersection.
            crossings=[]
            travel=[f for f in features if f['kind'] in ['river','road','path']]
            for i,a in enumerate(travel):
                for b in travel[i+1:]:
                    la,lb=LineString(a['geometry']['points']),LineString(b['geometry']['points']);cross=la.intersection(lb)
                    points=[cross] if cross.geom_type=='Point' else list(cross.geoms) if cross.geom_type=='MultiPoint' else []
                    if not cross.is_empty and not points:raise ValueError(f'Overlapping travel geometry on {key}')
                    for p in points:
                        if all(any(p.distance(Point(q))<1e-5 for q in [line.coords[0],line.coords[-1]]) for line in [la,lb]):continue
                        crossings.append({'a':a['id'],'b':b['id'],'at':[round(p.x,6),round(p.y,6)],'mode':'junction' if a['kind']==b['kind'] else 'bridge'})
            spec={'schema_version':1,'map':{'name':{'the-vael':'The Vael','serevain':'Serevain','the-nacre-crown':'The Nacre Crown'}[key],'purpose':'regional','scale_tier':'landmass','frame':{'width':1200,'height':800,'units':'schematic'},'extent':{'mode':'full_landmass'},'background_profile_id':'water'},'geometry':{'features':features,'connections':[],'constraints':[],'crossings':crossings},'presentation':{'style_id':'ultima_fantasy','view':'pictorial','landmark_prominence':'geographic'}}
        scale=8 if key=='the-vael' else 1;offset=[200,80] if key=='the-vael' else [100,25]
        spec['geometry']['features']=[f for f in spec['geometry']['features'] if not f['id'].startswith('register_')]
        for item in register['hubs']+register['small_places']:
            if item['land_key']!=key:continue
            if any(f.get('name')==item['name'] for f in spec['geometry']['features']):continue
            p=item['map_position'];spec['geometry']['features'].append({'id':'register_'+item['id'].lower(),'kind':'site','name':item['name'],'description':item.get('render_description',item.get('place_and_footprint',''))+' Keep this mark tiny at continent scale.','physical_support':'Current schematic placement; show the described local terrain and approach, not an oversized city.','importance':'regional' if item['id'].startswith('H') else 'common','geometry':{'type':'point','position':[round(p[0]*scale+offset[0],6),round(p[1]*scale+offset[1],6)]}})
        d['map_specification']=spec
        d['map_specification_status']='Current agent-prepared generic Map App input; changing presentation does not change geography.'
    other['source']='Current schematic continent geography reconciled against owner corrections on 2026-12-03. Existing identities retained; historical painting coordinates are not authority.'

    world=read('geography/layouts/World_Map_Layout.json')
    transforms={'the-vael':(5.5,450,170),'avarra':(0.34,135,360),'serevain':(0.44,420,650),'the-nacre-crown':(0.4,1090,315)}
    names={'the-vael':'The Vael','avarra':'Avarra','serevain':'Serevain','the-nacre-crown':'The Nacre Crown'}
    world_lands=[]
    for key,d in lands.items():
        scale,dx,dy=transforms[key]
        def wt(points):return [[round(x*scale+dx,6),round(y*scale+dy,6)] for x,y in points]
        regions=[]
        for region in d['regions']:
            rec=copy.deepcopy(region);rec['points']=wt(region['points']);rec['holes']=[wt(r) for r in region.get('holes',[])];regions.append(rec)
        world_lands.append({'key':key,'name':names[key],'land_key':key,'coastline':wt(d['coastline']),'regions':regions,'ridges':[wt(r['points'] if isinstance(r,dict) else r) for r in d.get('ridges',[])],'rivers':[wt(r['points'] if isinstance(r,dict) else r) for r in d.get('rivers',[])],'hubs':[{'id':h['id'],'name':h['name'],'position':wt([h['map_position']])[0]} for h in register['hubs'] if h['land_key']==key],'minor_sites':[],'continent_to_world_transform':{'uniform_scale':scale,'origin':[dx,dy]}})
    world['continents']=world_lands;world['source']='Uniform transforms of the current continent layouts; one shared geography, reconciled 2026-12-03.'
    world['seavoyages']=True;world['sea_access']={'ordinary_mainland_sea_travel':True,'nacre_maintained_sea_approach':False,'notes':'Nacre lacks a functioning sea harbor; this is not a global ban on sailing.'}
    world['coordinate_units']='schematic; world arrangement does not assign measured distances'
    config=read('config/atlas-config.json');config['reconciled_at']=DATE;config['geographic_authority']='Current continent map_specification fields and the location register; older painting/marker pixels are provenance only.'
    for l in config['lands']:
        key=l['key'];l['layout_file']='geography/layouts/The_Vael_Continent_Layout.json' if key=='the-vael' else 'geography/layouts/Other_Continents_Layout.json';l['layout_record_key']='root' if key=='the-vael' else 'nacre' if key=='the-nacre-crown' else key
        l['small_site_range_role']='Stable source-ID range, not an exclusive geographic assignment.'
        l['small_site_ids']=[x['id'] for x in register['small_places'] if x['land_key']==key]
        if key=='avarra':l['old_layout_requires_reconciliation']=False;l['amendment_status']='implemented'
    write('geography/layouts/The_Vael_Continent_Layout.json',vael);write('geography/layouts/Other_Continents_Layout.json',other);write('geography/layouts/World_Map_Layout.json',world);write('locations/location_register.json',register);write('config/atlas-config.json',config)
    for filename in ['geography/markers/Continent_Key_Markers.json','geography/markers/Closer_Continent_Inputs.json','geography/markers/Regional_Reference_Markers.json']:
        data=read(filename)
        if isinstance(data,dict):data['authority_status']='Historical image-coordinate reference only. Use current layout/map_specification and register coordinates for new maps.'
        else:
            for item in data:
                if isinstance(item,dict):item['authority_status']='Historical image-coordinate reference only; not current geographic coordinates.'
        write(filename,data)
    active=read('manifests/active-world-derivatives.json')
    for item in active:
        p=ROOT/item['destination']
        item['current_sha256']=hashlib.sha256(p.read_bytes()).hexdigest();item['current_reconciled_at']=DATE;item['sha256_role']='Historical derivation hash; current_sha256 tracks the reconciled active document.'
    write('manifests/active-world-derivatives.json',active)
    print(json.dumps({'lands':4,'small_places':len(register['small_places']),'hubs':len(register['hubs']),'counts':{k:sum(x['land_key']==k for x in register['small_places']) for k in lands},'reassigned_ids':reassigned,'vertex_requests':0,'catalog_writes':0}))


if __name__=='__main__':
    main()
