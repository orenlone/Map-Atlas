"""Read-only checks for the current playable atlas and its generic map inputs."""
from __future__ import annotations
import hashlib
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

from shapely.geometry import LineString, Point, Polygon

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(Path(__file__).resolve().parent/'validation'))
from map_contract import validate


def main():
    issues=[];checks=0
    def check(condition,message):
        nonlocal checks
        checks+=1
        if not condition:issues.append(message)
    def read(name):return json.loads((ROOT/name).read_text(encoding='utf-8'))
    vael=read('geography/layouts/The_Vael_Continent_Layout.json')
    other=read('geography/layouts/Other_Continents_Layout.json')
    lands={'the-vael':vael,**{d['land_key']:d for d in other['continents']}}
    shapes={key:Polygon(d['coastline']) for key,d in lands.items()}
    for key,d in lands.items():
        land=shapes[key];check(land.is_valid,key+': invalid coast')
        check(d['coordinate_units']=='schematic',key+': misleading coordinate units')
        check(not validate(d['map_specification']),key+': map input rejected: '+json.dumps(validate(d['map_specification'])))
        # Copied regional records can mention public geographic relationships.
        # Inspect active geometry here, not those separate metadata records.
        check(not re.search(r'\bVey\b',json.dumps(d['map_specification']),re.I),key+': excluded private-adventure data in active geometry')
        for i,region in enumerate(d['regions']+d.get('water_regions',[])):
            q=Polygon(region['points'],region.get('holes',[]))
            check(q.is_valid and land.buffer(1e-5).covers(q),f'{key}: terrain/water {i} lies offshore or is invalid')
        for collection in ['rivers','ridges','roads','paths']:
            for i,line in enumerate(d.get(collection,[])):
                points=line['points'] if isinstance(line,dict) else line
                check(land.buffer(1e-5).covers(LineString(points)),f'{key}: {collection} {i} leaves land')
        for item in d.get('hubs',[])+d.get('sites',[]):
            p=item['position'] if isinstance(item,dict) else item[2:4]
            check(land.buffer(1e-5).covers(Point(p)),f'{key}: offshore anchor {item}')
    reg=read('locations/location_register.json');plan=ROOT/reg['source'];lines=plan.read_text(encoding='utf-8').splitlines()
    check(reg['source_sha256']==hashlib.sha256(plan.read_bytes()).hexdigest(),'Location register source hash is stale')
    check({x['id'] for x in reg['small_places']}=={f'S{i:03}' for i in range(1,141)},'Stable 140-place identity set changed')
    check(len(reg['small_places'])==140,'Small-place count is not 140')
    check({x['id'] for x in reg['hubs']}=={f'H{i}' for i in range(1,8)},'Seven hub identities changed')
    all_items=reg['small_places']+reg['hubs']+reg['terminals']
    index={x['id']:x for x in all_items};graph={x['id']:set() for x in all_items}
    def link(a,b):
        check(a in graph and b in graph,f'Unknown travel endpoint {a}/{b}')
        if a in graph and b in graph:graph[a].add(b);graph[b].add(a)
    for d in lands.values():
        for site in d.get('sites',[]):
            if isinstance(site,dict) and site.get('id'):
                graph.setdefault(site['id'],set())
    for item in all_items:
        check(item['land_key'] in lands,item['id']+': unknown land')
        check(shapes[item['land_key']].buffer(1e-5).covers(Point(item['map_position'])),item['id']+': offshore primary position')
        for pos in item.get('secondary_positions',[]):check(shapes[pos['land_key']].buffer(1e-5).covers(Point(pos['map_position'])),item['id']+': offshore paired position')
        if 'access' in item:link(item['id'],item['access']['anchor_id'])
        if item['id'].startswith('T'):
            ref=re.search(r'\b[HS]\d+\b',item['location_reference']).group();link(item['id'],ref)
        number=item.get('source_line',0)
        check(0<number<=len(lines) and item['name'].replace('’',"'") in lines[number-1].replace('’',"'") and (not item['id'].startswith('S') or lines[number-1].replace('**','').startswith(item['id']+' ')),item['id']+': stale source line')
    for route in reg['routes']:link(route['from_terminal_id'],route['to_terminal_id'])
    for collection in ['ground_routes','water_routes']:
        for route in reg[collection]:
            link(route['from'],route['to'])
            if 'destination_component' in route:check(bool(index[route['to']].get('secondary_positions')),route['id']+': missing opposite-shore component')
    seen=set();todo=['H1']
    while todo:
        node=todo.pop()
        if node in seen:continue
        seen.add(node);todo.extend(graph[node]-seen)
    check(all(x['id'] in seen for x in all_items),'Transport graph leaves a registered location unreachable')
    config=read('config/atlas-config.json')
    for land in config['lands']:
        check(set(land['small_site_ids'])=={x['id'] for x in reg['small_places'] if x['land_key']==land['key']},land['key']+': config membership mismatch')
    check(not next(x for x in config['lands'] if x['key']=='avarra')['old_layout_requires_reconciliation'],'Avarra still marked unreconciled')
    world=read('geography/layouts/World_Map_Layout.json')
    check(world['seavoyages'] and not world['sea_access']['nacre_maintained_sea_approach'],'Global sailing / Nacre harbor contradiction')
    world_shapes={}
    for d in world['continents']:
        t=d['continent_to_world_transform'];scale=t['uniform_scale'];dx,dy=t['origin']
        coast=[[round(x*scale+dx,6),round(y*scale+dy,6)] for x,y in lands[d['land_key']]['coastline']]
        check(coast==d['coastline'],d['land_key']+': world coast differs from continent')
        world_shapes[d['land_key']]=Polygon(d['coastline'])
    for i,a in enumerate(world_shapes):
        for b in list(world_shapes)[i+1:]:check(world_shapes[a].intersection(world_shapes[b]).area<1e-5,f'World landmasses overlap: {a}/{b}')
    check(world_shapes['avarra'].centroid.x<world_shapes['the-vael'].centroid.x,'Avarra no longer west of The Vael')
    check(world_shapes['serevain'].centroid.y>world_shapes['the-vael'].centroid.y,'Serevain no longer south of The Vael')
    check(world_shapes['the-nacre-crown'].centroid.x>world_shapes['the-vael'].centroid.x,'Nacre no longer offshore east')
    for item in read('manifests/active-world-derivatives.json'):
        check(item['current_sha256']==hashlib.sha256((ROOT/item['destination']).read_bytes()).hexdigest(),item['destination']+': stale current derivation hash')
    manifest_file=ROOT/'references/manifest.json'
    if manifest_file.exists():
        manifest=json.loads(manifest_file.read_text(encoding='utf-8'))
        for entry in manifest.get('files',[]):
            ref_path=ROOT/entry['path']
            check(ref_path.exists(),f'references: missing file {entry["path"]}')
            if ref_path.exists():
                check(entry['sha256']==hashlib.sha256(ref_path.read_bytes()).hexdigest(),f'references: stale sha256 for {entry["path"]}')
    intake_file=ROOT/'metadata/intake-v2.json'
    if intake_file.exists():
        intake=json.loads(intake_file.read_text(encoding='utf-8'))
        for table in ('regions','locations','landmarks'):
            for row in intake.get(table,[]):
                for img in row.get('reference_images',[]):
                    check((ROOT/img['path']).exists(),f'{table}: missing reference_image {img["path"]} on {row["id"]}')
    markdown=[ROOT/'README.md']+list((ROOT/'sources').rglob('*.md'))
    for file in markdown:
        for raw in re.findall(r'\]\(([^)]+)\)',file.read_text(encoding='utf-8')):
            target=unquote(raw.strip('<>').split('#')[0])
            if not target or re.match(r'^(https?|mailto):',target):continue
            check((file.parent/target).exists(),str(file.relative_to(ROOT))+': broken link '+target)
    print(json.dumps({'status':'passed' if not issues else 'failed','checks':checks,'issues':issues,'lands':len(lands),'small_places':len(reg['small_places']),'hubs':len(reg['hubs']),'reachable_entities':len(seen)},indent=2))
    return bool(issues)


if __name__=='__main__':raise SystemExit(main())
