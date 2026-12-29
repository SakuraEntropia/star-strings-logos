"""Outline only the complex-script title lettering. Ordinary builds use the cache.

Regeneration: python tools/shape_titles.py /path/to/truetype/noto
Requires uharfbuzz, fonttools and shapely. No fonts are embedded or distributed.
"""
import hashlib
import json
import sys
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.basePen import BasePen
from shapely import Polygon, make_valid, union_all
from shapely.affinity import affine_transform

BASE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE))
from localizations import SHAPED, RTL  # noqa: E402


SCRIPTS = {
    'KufiArabic': 'ar fa', 'SansArabic': 'ps ur ug sd', 'SansHebrew': 'he',
    'SansDevanagari': 'hi mr ne', 'SansBengali': 'bn as', 'SansOriya': 'or', 'SansTamil': 'ta',
    'SansTelugu': 'te', 'SansMalayalam': 'ml', 'SansKannada': 'kn',
    'SansGurmukhi': 'pa', 'SansGujarati': 'gu', 'SansSinhala': 'si',
    'LoopedThai': 'th', 'LoopedLao': 'lo', 'SansKhmer': 'km', 'SansMyanmar': 'my',
    'SansArmenian': 'hy', 'SansGeorgian': 'ka', 'SansEthiopic': 'am',
}


class FlatPen(BasePen):
    """Sample curves before reducing each connected shape to a faceted outline."""
    def __init__(self):
        super().__init__(None)
        self.rings = []

    def _moveTo(self, pt):
        self.rings.append([pt])

    def _lineTo(self, pt):
        self.rings[-1].append(pt)

    def _qCurveToOne(self, control, end):
        start = self.rings[-1][-1]
        for t in (.2, .4, .6, .8, 1):
            self._lineTo(tuple((1-t)**2*a + 2*t*(1-t)*b + t*t*c
                               for a, b, c in zip(start, control, end)))

    def _curveToOne(self, c1, c2, end):
        start = self.rings[-1][-1]
        for t in (.125, .25, .375, .5, .625, .75, .875, 1):
            self._lineTo(tuple((1-t)**3*a + 3*(1-t)**2*t*b + 3*(1-t)*t*t*c + t**3*d
                               for a, b, c, d in zip(start, c1, c2, end)))

    def polygons(self):
        # OpenType outlines use opposing winding for counters. Preserve overlapping
        # outer contours and the islands inside holes, including small vowel signs.
        polys = [Polygon(r) for r in self.rings if len(r) >= 3]
        if not polys:
            return []
        polys.sort(key=lambda p: p.area, reverse=True)
        direction = polys[0].exterior.is_ccw
        shape = Polygon()
        for p in polys:
            positive = p.exterior.is_ccw == direction
            face = make_valid(p)
            shape = shape.union(face) if positive else shape.difference(face)
        return polygons(shape)


def polygons(obj):
    if obj.is_empty:
        return []
    if obj.geom_type == 'Polygon':
        return [obj]
    return [p for geo in getattr(obj, 'geoms', ()) for p in polygons(geo)]


def shape_line(font, key, text):
    if not text:
        return None
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    buf.language = key
    assert buf.direction == ('rtl' if key in RTL else 'ltr')
    hb.shape(font, buf)
    x = y = 0
    parts = []
    for glyph, pos in zip(buf.glyph_infos, buf.glyph_positions, strict=True):
        if not glyph.codepoint:
            raise ValueError(f'{key} missing glyph for {text[glyph.cluster:]}')
        pen = FlatPen()
        font.draw_glyph_with_pen(glyph.codepoint, pen)
        for poly in pen.polygons():
            parts.append(affine_transform(poly, [1, 0, 0, -1, x+pos.x_offset, -y-pos.y_offset]))
        x += pos.x_advance
        y += pos.y_advance
    shape = union_all(parts)
    em = font.face.upem
    # Remove sub-unit seams at cursive joins before simplifying the outside.
    shape = shape.buffer(em*.001, join_style='mitre').buffer(-em*.001, join_style='mitre')
    x0, y0, x1, y1 = shape.bounds
    scale = 512 / (y1-y0)
    def pairs(r):
        points = [(round((x-x0)*scale), round((y-y0)*scale)) for x, y in list(r.coords)[:-1]]
        return [p for i, p in enumerate(points) if p != points[i-1]]
    contours = []
    for part in sorted(polygons(shape), key=lambda p: (p.bounds[0], p.bounds[1])):
        if part.area < em * em * .00002:
            continue
        p = part.simplify(min(em*.012, .1*part.area**.5), preserve_topology=True)
        rings = [pairs(r) for r in [p.exterior, *p.interiors]]
        if len(rings[0]) >= 3:
            contours.append([r for r in rings if len(r) >= 3])
    return [round((x1-x0)*scale), contours]


def generate(font_dir):
    data = {}
    for script, names in SCRIPTS.items():
        filename = f'Noto{script}-Bold.ttf'
        raw = (font_dir / filename).read_bytes()
        font = hb.Font(hb.Face(raw))
        for key in names.split():
            data[key] = {
                'source': filename, 'sha256': hashlib.sha256(raw).hexdigest(),
                'text': SHAPED[key][2:],
                'art': [shape_line(font, key, line) for line in SHAPED[key][2:]],
            }
    assert data.keys() == SHAPED.keys()
    entries = [f'"{k}":' + json.dumps(data[k], ensure_ascii=False, separators=(',', ':'))
               for k in sorted(data)]
    (BASE/'outlines.json').write_bytes(('{\n'+',\n'.join(entries)+'\n}\n').encode('utf-8'))


if __name__ == '__main__':
    generate(Path(sys.argv[1]) if len(sys.argv)>1 else Path('/usr/share/fonts/truetype/noto'))
