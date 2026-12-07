"""Validation-only copy of the Atlas's stored version-1 layout contract.

Not the LIVE submission API. No network, lore imports or image generation.
See README.md here for source provenance and the split/rejoin correction.
"""
from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

from jsonschema import Draft202012Validator
from shapely.geometry import LineString, Point, Polygon, box
from shapely.validation import explain_validity

SCHEMA = json.loads(Path(__file__).with_name('map_job.schema.json').read_text(encoding='utf-8'))
PROFILES = {
    'plain': {'description': 'Ordinary open ground; preserve the supplied surface and physical relationships.', 'color': '#eee4c5'},
    'forest': {'description': 'Woodland with layered canopy, understory and groundcover within the supplied boundaries.', 'color': '#9dc394'},
    'water': {'description': 'Surface water with supplied shorelines, flow directions and outlets.', 'color': '#a4d1e5'},
    'rock': {'description': 'Exposed rock and relief in the supplied positions; do not infer a new mountain barrier.', 'color': '#b8b2ad'},
    'snow': {'description': 'Snow or frozen ground restricted to the supplied cold area.', 'color': '#e6edf4'},
    'wetland': {'description': 'Wet ground with supplied drainage and usable dry-ground connections.', 'color': '#a0c7ba'},
    'desert': {'description': 'Dry open ground with supplied rock, sand and sparse vegetation.', 'color': '#dcc28d'},
}
LINE_KINDS = {'river', 'road', 'path', 'ridge', 'cliff', 'barrier'}
TRAVEL_KINDS = {'road', 'path', 'river'}


def pointer(parts):
    return '/' + '/'.join(str(p).replace('~', '~0').replace('/', '~1') for p in parts)


def canonical_bytes(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False).encode('utf-8')


def digest(value):
    return hashlib.sha256(canonical_bytes(value)).hexdigest()


def geometry(feature):
    g = feature['geometry']
    if g['type'] == 'point':
        return Point(g['position'])
    if g['type'] == 'polyline':
        return LineString(g['points'])
    return Polygon(g['outer'], g.get('holes', []))


def validate(spec):
    errors = []

    def error(path, code, message):
        errors.append({'path': path, 'code': code, 'message': message})

    def finite(value, parts=()):
        if isinstance(value, float) and not math.isfinite(value):
            error(pointer(parts), 'non_finite', 'All numeric values must be finite.')
        elif isinstance(value, dict):
            for k, v in value.items():
                finite(v, (*parts, k))
        elif isinstance(value, list):
            for i, v in enumerate(value):
                finite(v, (*parts, i))

    finite(spec)
    for e in Draft202012Validator(SCHEMA).iter_errors(spec):
        error(pointer(e.absolute_path), 'schema_' + e.validator, e.message)
    if errors:
        return errors

    frame = spec['map']['frame']
    width, height = frame['width'], frame['height']
    if width / height > 8 or height / width > 8:
        error('/map/frame', 'unsupported_aspect', 'Frame aspect ratio must be between 1:8 and 8:1.')
    envelope = box(0, 0, width, height)
    tolerance = max(width, height) * 1e-6
    profiles = dict(PROFILES)
    for i, p in enumerate(spec['geometry'].get('profile_definitions', [])):
        if p['id'] in profiles:
            error(f'/geometry/profile_definitions/{i}/id', 'duplicate_profile', 'Profile IDs must be unique; built-in definitions cannot be overwritten.')
        profiles[p['id']] = p
    if spec['map']['background_profile_id'] not in profiles:
        error('/map/background_profile_id', 'unknown_profile', 'Choose a registered profile or supply its complete physical definition.')
    features, shapes, indices = {}, {}, {}
    for i, f in enumerate(spec['geometry']['features']):
        base = f'/geometry/features/{i}'
        if f['id'] in features:
            error(base + '/id', 'duplicate_id', 'Feature IDs must be unique.')
        features[f['id']] = f
        indices[f['id']] = i
        if f.get('profile_id') and f['profile_id'] not in profiles:
            error(base + '/profile_id', 'unknown_profile', 'Profile is not registered or defined in this job.')
        try:
            shape = geometry(f)
            if shape.is_empty or not shape.is_valid or (shape.geom_type == 'Polygon' and shape.area <= 0) or (shape.geom_type == 'LineString' and shape.length <= 0):
                error(base + '/geometry', 'invalid_geometry', explain_validity(shape))
            elif not envelope.buffer(tolerance).covers(shape):
                error(base + '/geometry', 'outside_frame', 'Required geometry must remain inside the declared coordinate frame.')
            else:
                shapes[f['id']] = shape
        except (ValueError, TypeError) as exc:
            error(base + '/geometry', 'invalid_geometry', str(exc))
        if frame['units'] != 'schematic' and f['kind'] in {'road', 'path'} and 'width' not in f:
            error(base + '/width', 'required_width', 'Measured routes require their usable width in frame units.')
    if spec['map']['extent']['mode'] == 'full_landmass':
        if spec['map']['background_profile_id'] != 'water' or not any(f['kind'] == 'land' for f in features.values()):
            error('/map/extent', 'landmass_definition', 'A full landmass needs water background and an explicit land polygon.')
        for f in features.values():
            if f['kind'] == 'land' and f['id'] in shapes and shapes[f['id']].distance(envelope.boundary) <= tolerance:
                error(f'/geometry/features/{indices[f["id"]]}/geometry', 'ocean_margin', 'A complete landmass must leave an ocean margin at every frame edge.')

    if errors:
        return errors

    edges = {
        'edge:north': LineString([(0, 0), (width, 0)]),
        'edge:south': LineString([(0, height), (width, height)]),
        'edge:west': LineString([(0, 0), (0, height)]),
        'edge:east': LineString([(width, 0), (width, height)]),
    }
    graph, connections = {}, {}
    for i, c in enumerate(spec['geometry']['connections']):
        base = f'/geometry/connections/{i}'
        if c['id'] in connections:
            error(base + '/id', 'duplicate_id', 'Connection IDs must be unique.')
        connections[c['id']] = c
        targets = {**shapes, **edges}
        if c['from'] not in targets or c['to'] not in targets or c['via'] not in shapes:
            error(base, 'unknown_reference', 'Connection endpoints and route must reference declared features or edge:north/east/south/west.')
            continue
        route = shapes[c['via']]
        if route.geom_type != 'LineString':
            error(base + '/via', 'route_geometry', 'Connections require a polyline route.')
            continue
        ends = [Point(route.coords[0]), Point(route.coords[-1])]
        forward = ends[0].distance(targets[c['from']]) <= tolerance and ends[1].distance(targets[c['to']]) <= tolerance
        reverse = ends[1].distance(targets[c['from']]) <= tolerance and ends[0].distance(targets[c['to']]) <= tolerance
        if not forward and (c['directed'] or not reverse):
            error(base, 'endpoint_mismatch', 'Route endpoints must physically meet the referenced features in the declared direction.')
        if c['kind'] == 'drainage':
            if not c['directed'] or features[c['via']]['kind'] != 'river':
                error(base, 'drainage_direction', 'Drainage must be directed downstream along a river feature.')
            start, end = features.get(c['from'], {}), features.get(c['to'], {})
            if 'elevation' in start and 'elevation' in end and end['elevation'] > start['elevation']:
                error(base, 'uphill_drainage', 'A river outlet cannot be above its source.')
        else:
            graph.setdefault(c['from'], set()).add(c['to'])
            if not c['directed']:
                graph.setdefault(c['to'], set()).add(c['from'])

    crossings = spec['geometry'].get('crossings', [])
    for i, c in enumerate(crossings):
        if c['a'] not in shapes or c['b'] not in shapes:
            error(f'/geometry/crossings/{i}', 'unknown_reference', 'Crossing features must exist.')
        elif any(shapes[c[k]].distance(Point(c['at'])) > tolerance for k in ('a', 'b')):
            error(f'/geometry/crossings/{i}/at', 'crossing_mismatch', 'Crossing point must lie on both referenced features.')
    lines = [f for f in features.values() if f['kind'] in TRAVEL_KINDS]
    for i, a in enumerate(lines):
        for b in lines[i + 1:]:
            sa, sb = shapes[a['id']], shapes[b['id']]
            intersection = sa.intersection(sb)
            if intersection.is_empty:
                continue
            # Two channels may share both split and rejoin endpoints (MultiPoint).
            # Every interior intersection still needs its own declared meaning.
            points = [intersection] if intersection.geom_type == 'Point' else list(intersection.geoms) if intersection.geom_type == 'MultiPoint' else []
            def explained(point):
                if all(any(point.distance(Point(x)) <= tolerance for x in (shape.coords[0], shape.coords[-1])) for shape in (sa, sb)):
                    return True
                return any({c['a'], c['b']} == {a['id'], b['id']} and Point(c['at']).distance(point) <= tolerance for c in crossings)
            if not points or not all(explained(point) for point in points):
                error(f'/geometry/features/{indices[a["id"]]}/geometry', 'ambiguous_crossing', f'Crossing with {b["id"]} needs an explicit junction/bridge/overpass/blocked record; overlapping routes must be split into shared segments.')

    for i, c in enumerate(spec['geometry']['constraints']):
        base = f'/geometry/constraints/{i}'
        if c['a'] not in shapes or ('b' in c and c['b'] not in shapes):
            error(base, 'unknown_reference', 'Constraint features must exist.')
            continue
        a, b = shapes[c['a']], shapes.get(c.get('b'))
        kind = c['type']
        valid = True
        if kind == 'contains':
            valid = a.covers(b)
        elif kind == 'disjoint':
            valid = a.disjoint(b)
        elif kind == 'north_of':
            valid = a.bounds[3] <= b.bounds[1]
        elif kind == 'min_distance':
            valid = a.distance(b) >= c['value']
        elif kind == 'min_width':
            valid = features[c['a']].get('width', 0) >= c['value']
        elif kind == 'downhill':
            fa, fb = features[c['a']], features[c['b']]
            valid = 'elevation' in fa and 'elevation' in fb and fa['elevation'] >= fb['elevation']
        elif kind == 'connected':
            pending, seen = [c['a']], set()
            while pending:
                node = pending.pop()
                if node not in seen:
                    seen.add(node)
                    pending.extend(graph.get(node, set()) - seen)
            valid = c['b'] in seen
        if not valid:
            error(base, 'constraint_failed', f'{kind} requirement is not satisfied by the submitted geometry/connections.')
    return errors


def contract():
    return {
        'schema': SCHEMA, 'environment_profiles': PROFILES,
        'coordinate_convention': 'Top-left origin; x increases east/right, y increases south/down. All geometry is explicit; ASCII/prose is not rendered directly.',
        'submission': 'POST /api/map-jobs with this exact specification. Invalid submissions return 422 field errors. After acceptance the application performs all remaining stages.',
    }
