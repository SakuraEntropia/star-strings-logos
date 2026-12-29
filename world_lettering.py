"""Additional lettering for the multilingual wordmarks, in 100-unit cells."""
import json
import math
import unicodedata
from functools import lru_cache
from pathlib import Path
from xml.sax.saxutils import escape

from localizations import BLOCK, SHAPED, RTL, full_title


# Outlines use the same pen convention as build_hand_drawn.py. The fold of a
# stroke is a second polygon in local coordinates, separate from its outline.
EXTRA = {
    'B': """
    P 6,7 72,1 92,15 84,43 73,47 95,56 89,83 71,94 7,98 / 32,22 58,19 66,25 58,39 31,41 / 30,58 65,57 67,71 59,77 31,79
    L 6,7 32,22 31,41 30,58 31,79 7,98
    D 31,41 58,39 73,47 95,56 65,57 30,58""",
    'J': """
    P 16,7 97,2 94,22 83,24 87,76 68,95 16,98 4,64 25,59 35,79 57,74 57,26 13,29
    L 16,7 97,2 94,22 57,26 13,29
    D 4,64 25,59 35,79 57,74 68,95 16,98""",
    'K': """
    P 6,7 33,3 31,40 67,2 94,9 53,48 96,88 77,98 32,61 34,94 8,98
    L 31,40 67,2 94,9 53,48 31,58
    D 32,61 53,48 96,88 77,98""",
    'P': """
    P 5,7 72,1 96,17 86,52 64,62 34,62 34,93 8,99 11,22 3,22 / 35,24 64,19 71,27 64,41 34,43
    L 5,7 72,1 96,17 64,19 35,24 11,22 3,22
    D 34,43 64,41 86,52 64,62 34,62""",
    'W': """
    P 2,7 21,2 30,64 45,22 58,20 72,61 81,3 98,7 82,95 65,98 50,54 36,94 17,98
    L 2,7 21,2 30,64 17,98
    D 72,61 81,3 98,7 82,95""",
    'X': """
    L 3,88 68,4 93,6 30,99
    P 3,10 27,1 61,44 97,91 73,98 39,54
    D 39,54 61,44 97,91 73,98""",
    'Y': """
    P 4,10 25,1 51,39 72,3 97,8 63,55 64,95 37,99 38,55
    L 4,10 25,1 51,39 38,55
    D 38,55 63,55 64,95 37,99""",
    'Z': """
    P 5,8 91,1 94,18 38,78 93,73 96,92 9,98 4,82 59,24 9,29
    L 5,8 91,1 59,24 9,29
    D 38,78 93,73 96,92 9,98""",
    'Ə': """
    P 10,16 27,3 78,7 95,24 93,78 75,96 20,92 5,77 3,42 69,41 64,26 31,21 25,32 / 29,60 69,60 65,73 36,74
    L 10,16 27,3 78,7 64,26 31,21 25,32
    D 69,41 95,24 93,78 75,96 65,73 69,60""",
    'Г': """
    P 8,10 94,2 93,28 33,27 35,91 9,98
    L 8,10 94,2 93,28 33,27""",
    'И': """
    P 7,9 31,4 29,59 71,5 95,2 91,95 68,99 70,42 29,93 8,96
    L 7,9 31,4 29,59 8,96
    D 71,5 95,2 91,95 68,99 70,42""",
    'Л': """
    P 3,80 16,72 28,8 89,2 94,94 68,98 65,25 48,27 36,85 11,98
    L 3,80 16,72 28,8 48,27 36,85 11,98""",
    'Ж': """
    L 0,11 16,4 45,37 44,58 14,99 0,89 29,47
    P 52,38 83,1 99,8 70,46 99,89 82,96 54,58
    D 40,7 59,4 59,94 42,98""",
    'Ц': """
    P 5,6 29,2 28,71 63,69 61,9 86,5 86,68 97,67 95,101 78,104 74,89 7,93
    L 5,6 29,2 28,71 7,93
    D 63,69 61,9 86,5 86,68""",
    'Ч': """
    L 7,9 33,3 31,40 72,42 73,62 22,60 5,46
    P 68,4 96,2 90,94 65,98""",
    'Ш': """
    P 3,6 23,4 24,76 39,75 41,11 60,8 59,74 76,72 75,5 96,2 94,92 7,98
    L 3,6 23,4 24,76 7,98
    D 39,75 41,11 60,8 59,74""",
    'Э': """
    P 7,13 29,2 80,6 94,23 91,79 70,97 23,93 4,78 16,63 33,75 59,77 68,66 69,32 58,23 34,22 20,32
    D 29,43 78,38 76,55 31,61
    L 7,13 29,2 80,6 58,23 34,22 20,32""",
    'Ұ': """
    P 4,7 27,2 51,41 76,2 96,8 62,54 61,96 40,99 38,54
    L 4,7 27,2 51,41 38,54
    D 17,62 83,57 81,71 18,73""",
    'Δ': """
    P 2,94 36,8 62,1 99,91 / 32,75 49,31 68,74
    L 2,94 36,8 62,1 49,31 32,75
    D 2,94 32,75 68,74 99,91""",
    'Π': """
    P 6,8 91,2 95,95 69,98 66,24 31,28 34,94 10,99
    L 6,8 91,2 66,24 31,28
    D 66,24 91,2 95,95 69,98""",
    'Σ': """
    P 5,6 93,2 91,22 40,24 67,47 38,77 93,73 97,95 6,98 5,80 38,50 6,24
    L 5,6 93,2 91,22 40,24
    D 38,77 93,73 97,95 6,98""",
    '’': 'D 23,6 82,2 68,27 32,41 23,34 42,23',
    '-': 'D 7,43 94,37 92,54 8,61',
}
EXTRA['Đ'] = '''P 12,5 70,8 96,25 91,77 65,98 14,92 / 36,24 60,26 71,35 68,66 57,76 35,73
    L 12,5 36,24 35,73 14,92
    D 1,44 52,39 52,56 3,61'''
EXTRA['Ҳ'] = EXTRA['X'] + '\nD 78,87 98,88 96,112 81,114'
# Only true structural matches share a drawing. Text always uses native code points.
MATCH = dict(zip('АЕКХІЅΑΕΙΟΡΤΧ', 'AEKXISAEIOPTX', strict=True))

# Accents are polygons of their own. Vietnamese can require two above one letter.
MARKS = {
    '̇': 'L 30,-20 70,-22 69,-4 31,-5',
    '̀': 'L 24,-16 39,-23 71,-6 50,-3',
    '́': 'L 27,-6 59,-24 76,-16 42,-3',
    '̂': 'D 15,-8 44,-24 56,-24 86,-10 76,-4 50,-13 26,-3',
    '̃': 'L 11,-11 29,-23 62,-15 81,-23 88,-14 69,-4 33,-12 18,-4',
    '̄': 'L 17,-16 84,-21 82,-7 20,-5',
    '̈': 'D 16,-18 39,-22 40,-6 18,-3\nL 62,-20 85,-19 80,-3 60,-6',
    '̊': 'L 32,-19 46,-29 68,-25 73,-10 57,-2 35,-5 / 44,-18 58,-20 61,-13 49,-9',
    '̌': 'L 13,-20 27,-24 48,-13 76,-26 86,-18 57,-3 43,-4',
    '̛': 'L 77,3 85,-15 100,-14 94,6 82,13',
    '̣': 'D 38,104 62,101 63,115 40,119',
    '̧': 'L 42,91 56,91 55,102 70,107 56,119 33,118 34,109 48,109 41,104',
    '̨': 'L 76,90 91,91 74,108 91,106 90,117 63,119 56,112',
}

# Narrow I and punctuation need less space. A few wide letters carry extra strokes.
WIDTH = {'I': .54, 'L': .87, 'W': 1.35, 'M': 1.15, 'Ж': 1.42, 'Ш': 1.25,
         'Ы': 1.23, 'І': .54, 'Ι': .54, '’': .32, '-': .57, ' ': .45}


def fmt(x):
    return f'{x:.1f}'.removesuffix('.0')


def d_path(rings):
    return ' '.join('M'+' '.join(f'{fmt(x)},{fmt(y)}' for x, y in r)+'Z' for r in rings)


def group(ident, label, paths, border, attribute='letter'):
    # Outline the union of the strokes, leaving all coloured faces editable.
    white = ''.join(f'<path d="{d}"/>' for ink, d in paths)
    inks = ''.join(f'<path fill="{ink}" d="{d}"/>' for ink, d in paths)
    return (f'<g id="{ident}" data-{attribute}="{escape(label)}">\n'
            f'<g fill="white" stroke="white" stroke-width="{fmt(border)}">{white}</g>\n'
            f'{inks}\n</g>')


def upper(key, word):
    if key in ('az', 'tr'):
        word = word.replace('i', 'İ')
    if key == 'el':
        word = unicodedata.normalize('NFD', word).replace('́', '')
    return unicodedata.normalize('NFC', word.upper())


def cells(text):
    letter = None
    for symbol in unicodedata.normalize('NFD', text):
        if unicodedata.combining(symbol):
            marks.append(symbol)
        else:
            if letter is not None:
                yield letter, marks
            letter, marks = symbol, []
    if letter is not None:
        yield letter, marks


def read_paths(code):
    for line in code.strip().splitlines():
        ink, coords = line.split(maxsplit=1)
        yield ink, [[tuple(map(int, pair.split(','))) for pair in ring.split()]
                    for ring in coords.split('/')]


def letter_paths(letter, marks, glyphs):
    source = MATCH.get(letter, letter)
    drawing = EXTRA[source] if source in EXTRA else glyphs[source]
    yield from read_paths(drawing)
    # Single ink glyphs get a second colour at a change of stroke direction.
    if source in ('E', 'Е'):
        yield 'L', [[(6,3),(96,10),(91,29),(32,24)]]
    elif source in ('O', 'О'):
        yield 'L', [[(5,19),(23,4),(88,6),(65,22),(29,25)]]
    elif source in ('H', 'Н'):
        yield 'L', [[(29,44),(70,39),(69,58),(30,64)]]
    elif source == 'F':
        yield 'L', [[(4,6),(97,2),(96,25),(33,23),(12,22),(3,20)]]
    level = 0
    for mark in marks:
        on_top = mark not in '̧̨̛̣'
        dy = -23*level if on_top else 0
        for ink, rings in read_paths(MARKS[mark]):
            yield ink, [[(x,y+dy) for x,y in ring] for ring in rings]
        level += int(on_top)


def block_row(row, word, glyphs, colors):
    # Lay out in cap heights, including accents in the ink bounds before scaling.
    letters, cursor = [], 0
    for i, (base, marks) in enumerate(cells(word)):
        width = 100 * WIDTH.get(base, 1)
        if base != ' ':
            seed = (i+row*3) % 6
            shear = (-4,3,-2.5,4.5,2,-3)[seed]
            shift = (2,-4,4,-2,-3,3)[seed]
            slant = (-.02,.035,-.012,.04,-.03,.025)[seed]

            def pt(x,y):
                return cursor + x * width / 100 + shear*y/100, y + shift + slant*(x-50)
            faces = []
            for ink, rings in letter_paths(base, marks, glyphs):
                if row == 1:
                    ink = 'D'
                elif ink == 'D' and base in 'EOHFMІIЕОН’':
                    ink = 'D' if seed == 4 else 'P'
                elif seed == 2 and base in 'SСТTЛ':
                    ink = {'P':'L', 'L':'P', 'D':'P'}[ink]
                faces.append((colors[ink], [[pt(x,y) for x,y in ring] for ring in rings]))
            letters.append((unicodedata.normalize('NFC', base+''.join(marks)), faces))
        cursor += width + (4 if row == 1 else 2.2)
    if not letters:
        return None
    points = [p for _, paths in letters for _, rings in paths for ring in rings for p in ring]
    xs, ys = zip(*points)
    return letters, (min(xs),min(ys),max(xs)-min(xs),max(ys)-min(ys))


def place_block(key, row, data, left, top, width, cap_height):
    letters, (x0, y0, w, _) = data
    def place(rings):
        return [[(left + (x-x0)*width/w, top + (y-y0)*cap_height/100)
                 for x,y in ring] for ring in rings]
    border = min(9, max(4.4, cap_height*.059))
    return [group(f'{key}-{row+1}-{i+1}', letter,
                  [(c, d_path(place(rings))) for c, rings in paths], border)
            for i, (letter,paths) in enumerate(letters)]


def blocks(key, glyphs, colors):
    words = [upper(key, word) for word in BLOCK[key][2:]]
    first, link, last = [block_row(r,s,glyphs,colors) for r,s in enumerate(words)]
    a, b = first[1][2]/100, last[1][2]/100
    space = max(215, min(370, 36 * link[1][2]/100)) if link else 214
    width = round(min(1150, max(a*84 + space + 45, b*83 + 90, 834)))
    w1 = min(width-space-45, a*155)
    w2 = min(width-72, b*166)
    h1 = min(207, max(119, w1/a*1.52))
    h2 = min(217, max(124, w2/b*1.54))
    top_height = max(178 if link else 130, first[1][3]*h1/100)
    first_x = max(15, (width-space-w1-12)*.54)
    elements = place_block(key,0,first,first_x,
                           13+(top_height-first[1][3]*h1/100)/2,w1,h1)
    cx = (first_x+w1+width-10)/2
    if link:
        span = link[1][2]/100
        wl = min(space-14, span*70)
        hl = min(92, max(51, wl/span*1.27), (top_height-94)*100/link[1][3])
        link_y = 12+top_height-hl*link[1][3]/100
        elements += place_block(key,1,link,cx-wl/2,link_y,wl,hl)
        cap = (cx, (link_y-62)/2, 1.52)
    else:
        cap = (cx, (top_height-46)/2, 1.62)
    y2 = top_height+36
    elements += place_block(key,2,last,(width-w2)*.63,y2,w2,h2)
    return full_title(key,words), width, math.ceil(y2 + last[1][3]*h2/100+26), elements, cap


@lru_cache(maxsize=1)
def contours():
    return json.loads(Path(__file__).with_name('outlines.json').read_text(encoding='utf-8'))


def clip(ring, value):
    """Intersect a contour with a half-plane. Even-odd filling keeps the holes."""
    out = []
    a = ring[-1]
    p = value(*a)
    for b in ring:
        q = value(*b)
        if (p > 0) != (q > 0):
            out.append((a[0]+p*(b[0]-a[0])/(p-q), a[1]+p*(b[1]-a[1])/(p-q)))
        if q > 0:
            out.append(b)
        a, p = b, q
    return out


def ink_faces(outlines, row):
    """Fold colour at stroke joints without separating connected scripts."""
    main = 0
    for rings in outlines:
        xs, ys = zip(*rings[0])
        x, y, w, h = min(xs), min(ys), max(xs)-min(xs), max(ys)-min(ys)
        if row == 1:
            yield 'D', rings
            continue
        if h < 125 and w < 170:
            yield 'L' if main%2 else 'D', rings
            continue
        tone = ('P','P','L','P','D','P')[(main+row)%6]
        yield tone, rings
        main += 1
        if w < 110 or h < 140:
            continue
        # Anchor a diagonal facet inside each wide stroke or connected group.
        count = max(1, round(w / 440))
        for i in range(count):
            u = w / count
            start = x+i*u
            odd = (main + i + row) % 2
            def edge(a,b):
                return .35*u - (a-start) + (.49*h-(b-y))*(.37 if odd else -.32)
            part = [clip(clip(r, lambda a,b: a-start+.001), edge)
                    for r in rings if max(p[0] for p in r)>=start]
            part = [points for points in part if len(points)>2]
            if part:
                yield ('P' if tone!='P' else 'L' if odd else 'D'), part


def fitted_script(key, row, text, bounds, outlines, colors):
    x, y, w, h = bounds
    units, polygons = outlines
    def point(u, v):
        # Shear the entire line so vowel signs stay in registration.
        xf, yf = u/units, v/512
        dx = .036 if row == 0 else -.022
        dy = .045 if row != 1 else -.035
        return (x + w*xf + (yf-.5)*dx*h, y+h*(yf+(.5-xf)*dy))
    paths = [(colors[tone],d_path([[point(*p) for p in r] for r in rings]))
             for tone,rings in ink_faces(polygons,row)]
    return group(f'{key}-line-{row+1}',text,paths,min(9,max(4.2,h*.054)),'line')


def shaped(key, colors):
    _, _, *words = SHAPED[key]
    profile = contours()[key]
    if words != profile['text']:
        raise ValueError(f'Run tools/shape_titles.py after editing {key}')
    art = profile['art']
    a, link, b = [line[0]/512 if line else 0 for line in art]
    space = max(214,min(397,link*72))
    width = round(min(1150, max(a*123+space+53, b*112+100, 750)))
    first = min(width-space-70, max(381, a*207))
    last = min(width-98, max(370, b*203))
    h1 = min(222, max(127, first/a*1.08))
    h2 = min(224, max(133, last/b*1.08))
    top = max(h1,176 if link else 146)
    center = (width+first+9)/2
    if key in RTL:
        center = width-center
    def box(left, y, w, h):
        return width-left-w if key in RTL else left, y, w, h
    boxes = [box(22,17+(top-h1)/2,first,h1), None,
             box((width-last)*.6, top+44,last,h2)]
    if link:
        wl = min(space-12,link*116)
        hl = min(106,top-91,wl/link*1.12)
        boxes[1] = (center-wl/2, 15+top-hl, wl, hl)
        cap = (center,(top-hl-55)/2,1.54)
    else:
        cap = (center,(top-34)/2,1.66)
    groups = [fitted_script(key,i,words[i],box,art[i],colors)
              for i,box in enumerate(boxes) if box]
    return full_title(key,words), width, math.ceil(top+h2+73), groups, cap


def render(key, glyphs, colors, caption, shadow):
    if key in BLOCK:
        title,w,h,art,cap = blocks(key,glyphs,colors)
    else:
        title,w,h,art,cap = shaped(key,colors)
    elements = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" xml:lang="{key}" role="img" aria-label="{escape(title)}">',
        f'<title>{escape(title)}</title>', shadow,
        '<g id="title" filter="url(#shadow)" fill-rule="evenodd" stroke-linejoin="round">',
        *art, '</g>', caption(*(round(n,2) for n in cap)), '</svg>',
    ]
    return ('\n'.join(elements)+'\n').encode('utf-8')
