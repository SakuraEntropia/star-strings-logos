"""Build three editable title marks and their reproducible SVG archive."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

OUT = Path(__file__).resolve().parent
P, L, D = '#6944BD', '#A080E7', '#352052'


# Each line is a stroke or a folded face. A slash introduces a counter.
# Coordinates are in the glyph's own 100-unit drafting square.
CHINESE = {
    '来': """
    L 10,85 39,64 50,45 53,67 44,74 14,96
    L 27,32 38,36 26,61 15,56
    D 31,43 40,48 35,56 26,50
    L 67,24 78,30 64,52 54,48
    D 73,36 89,49 80,58 67,44
    P 37,5 56,3 57,54 94,71 91,86 56,64 52,99 40,98 46,53
    D 17,15 59,14 87,7 85,20 43,31 12,31""",
    '自': """
    P 20,24 40,2 51,12 32,28
    P 21,30 69,17 84,20 90,64 84,98 70,96 77,61 71,32 26,39
    L 10,26 26,31 30,68 28,80 68,71 68,84 34,93 8,97 4,86 15,84
    D 27,48 60,40 62,49 29,58
    D 28,64 59,56 62,67 29,74""",
    '星': """
    P 16,10 53,1 82,7 84,47 17,51 / 30,17 50,12 70,15 70,23 30,26 / 30,33 70,30 71,39 30,42
    L 16,10 30,17 30,42 17,51
    D 41,49 56,48 57,89 44,94
    P 28,59 79,53 81,62 28,68
    P 28,75 76,69 78,77 30,83
    L 10,91 59,86 93,87 86,99 13,101
    L 38,52 45,59 26,76 21,71""",
    '的': """
    D 12,23 27,17 31,5 42,8 38,18 53,16 55,89 10,96 / 23,33 41,29 42,48 22,50 / 22,61 42,58 43,78 22,82
    P 12,23 27,17 31,5 42,8 38,18 23,33 22,82 10,96
    L 71,7 83,11 77,26 94,22 99,29 95,91 67,98 63,87 83,82 85,36 55,43
    P 63,49 80,58 74,69 58,57""",
    '弦': """
    P 9,16 27,9 49,10 53,17 49,41 45,46 20,49 20,61 47,59 53,68 46,92 35,93 28,88 30,82 38,85 41,73 8,74 7,42 12,38 38,35 40,24 14,27
    L 8,74 7,42 12,38 20,49 20,61
    D 77,3 87,3 86,30 78,30
    L 69,32 83,31 69,51 84,49 89,57 73,76 95,71 97,83 59,91 56,81 71,61 57,64 52,55
    P 51,25 101,19 100,32 56,37
    D 83,77 89,71 109,89 101,97""",
    '乐': """
    L 23,22 30,16 75,3 82,15 34,29 31,44 17,53
    P 17,53 31,44 86,39 92,53 24,59
    D 24,64 36,71 18,93 7,86
    L 76,63 98,80 92,92 68,71
    P 51,96 45,90 51,81 51,34 65,29 65,89""",
}

LATIN = {
    'S': """
    P 7,12 94,1 91,37 74,35 69,20 34,23 33,36 89,57 90,84 77,98 12,95 5,69 24,65 31,81 65,79 63,65 9,53
    L 7,12 94,1 91,37 74,35 69,20 34,23
    D 63,65 89,57 90,84 77,98 65,79""",
    'T': """
    P 36,17 63,17 60,80 76,84 75,94 21,97 21,86 36,83
    L 1,7 97,2 92,26 59,23 6,31""",
    'R': """
    P 5,9 72,2 94,15 85,49 57,55 33,58 32,94 5,98 11,20 1,20 / 34,23 67,19 64,38 33,41
    L 5,9 72,2 94,15 67,19 34,23 11,20 1,20
    D 33,41 57,43 88,81 99,79 98,91 73,98 33,58""",
    'I': """
    P 6,9 87,2 92,17 62,21 65,80 91,85 93,98 8,93 6,81 35,79 29,24 7,28""",
    'N': """
    D 5,4 31,7 72,54 69,3 95,4 88,81 97,85 96,96 72,97 29,44 35,86 9,98 11,17 2,14
    P 5,4 31,7 72,54 72,97 29,44""",
    'G': """
    P 14,11 88,1 93,33 74,35 68,20 34,27 30,77 64,75 67,61 48,60 46,46 94,42 87,90 29,98 6,80
    L 46,46 94,42 67,61 48,60
    D 14,11 34,27 30,77 29,98 6,80""",
    'F': """D 4,6 97,2 96,25 33,23 32,45 79,40 78,59 33,62 38,94 9,98 12,22 3,20""",
    'O': """D 5,19 23,4 88,6 96,79 76,98 11,92 / 29,25 65,22 70,74 33,75""",
    'M': """D 2,9 30,3 52,41 76,2 97,7 91,93 72,97 73,33 52,69 30,38 32,94 9,97 11,21 3,21""",
    'H': """D 6,3 32,6 29,44 70,39 68,7 94,2 90,96 66,92 69,58 30,64 35,94 7,97""",
    'E': """D 6,3 96,10 91,29 32,24 34,42 80,45 79,60 32,60 31,80 94,73 96,90 9,99""",
    'A': """
    P 1,85 13,84 34,9 69,1 92,81 99,81 99,93 72,98 65,74 34,72 26,99 0,95 / 40,54 48,23 56,22 62,55
    L 1,85 13,84 34,9 50,5 40,54 26,99 0,95""",
}

# Draft each kana as interlocking, tapered strokes on a 100-unit square.
KANA = {
    'ス': [(P, [(5,10),(72,13),(93,5),(95,25),(55,61),(21,99),(11,93),
                  (37,57),(65,28),(8,30)]),
           (L, [(55,48),(85,76),(94,72),(99,80),(84,92),(45,60)])],
    'タ': [(L, [(30,2),(51,10),(42,21),(93,16),(97,31),(65,74),
                   (18,100),(11,92),(53,60),(74,32),(35,35),(10,57),(2,51)]),
           (P, [(30,38),(63,52),(54,66),(23,50)])],
    'ー': [(D, [(1,51),(54,43),(98,30),(96,55),(37,61),(5,70)])],
    'ト': [(P, [(20,2),(44,0),(43,54),(36,100),(19,99),(26,53)]),
           (D, [(18,39),(92,54),(94,71),(72,67),(15,46)])],
    'リ': [(L, [(9,9),(34,15),(27,64),(14,61)]),
           (P, [(68,4),(91,7),(82,59),(39,99),(29,93),(61,52)])],
    'ン': [(D, [(11,13),(34,8),(45,43),(36,49)]),
           (P, [(4,73),(45,64),(88,25),(96,30),(71,70),(22,94)])],
    'グ': [(P, [(37,3),(54,10),(44,25),(79,23),(86,37),(57,80),
                  (19,99),(13,91),(47,62),(63,38),(34,40),(9,61),(2,55)]),
           (L, [(61,0),(75,1),(73,26),(67,26)]),
           (D, [(83,5),(97,5),(89,31),(81,31)])],
    'よ': [(L, [(47,3),(66,6),(62,64),(91,80),(84,92),(58,77),(38,96),
                   (7,83),(12,62),(32,55),(46,59)], [(26,69),(23,77),(35,81),(43,71)]),
           (P, [(41,30),(91,21),(89,36),(43,41)])],
    'り': [(D, [(9,10),(29,14),(25,55),(19,64),(12,52)]),
           (P, [(63,5),(84,2),(82,58),(67,81),(31,100),(23,92),(58,60)])],
}


# x, y, width, height, horizontal shear at the baseline.
LAYOUT = {
    'zh': ('来自星星的弦乐', 750, 480, [
        (-5,3,213,230,0), (202,76,117,145,-4), (304,13,185,201,6),
        (470,35,169,180,-4), (89,254,157,166,5),
        (247,226,201,232,-6), (454,229,208,215,4)]),
    'ja': ('スターストリングスより', 880, 430, [
        (9,23,185,195,-7), (165,26,179,185,4), (335,22,116,179,-12),
        (435,15,169,199,-6), (602,76,174,128,4),
        (69,215,166,178,-2), (223,203,156,183,5),
        (369,214,155,181,-6), (526,207,171,189,0),
        (683,232,95,110,2), (778,228,88,118,-2)]),
    'en': ('STRINGS FROM THE STARS', 862, 398, [
        (11,16,118,167,-2), (126,10,111,172,4), (240,24,102,164,-5),
        (342,30,58,143,3), (402,13,104,168,1), (504,25,109,154,2),
        (613,11,109,161,-3),
        (724,72,27,38,1), (753,70,27,38,0), (781,71,27,38,0), (809,70,30,38,0),
        (734,113,28,38,0), (765,112,29,38,0), (796,113,29,38,0),
        (107,192,131,171,2), (238,187,133,179,-4), (365,185,138,190,2),
        (506,184,130,178,3), (642,178,127,174,0)]),
}


def layers(ch, index):
    if ch in KANA:
        for ink, *rings in KANA[ch]:
            if ch == "ス" and index == 3:
                ink = D if ink == L else P
            yield ink, rings
        return
    drawing = CHINESE[ch] if ch in CHINESE else LATIN[ch]
    for line in drawing.strip().splitlines():
        ink, coords = line.split(maxsplit=1)
        color = {'P': P, 'L': L, 'D': D}[ink]
        if ch == '星' and index == 3:
            color = {P: D, L: P, D: L}[color]
        if ch == 'S' and index in (6, 14):
            color = {P: L, L: P, D: P}[color]
        if ch == 'T' and index == 15:
            color = D if ink == 'L' else P
        if ch in LATIN and 7 <= index < 14:
            color = D
        yield color, [[tuple(map(int, p.split(','))) for p in ring.split()]
                      for ring in coords.split('/')]


def path_data(rings, box):
    x, y, width, height, shear = box

    def point(u, v):
        return f'{x+(width*u+shear*v)/100:.2f},{y+height*v/100:.2f}'

    return ' '.join('M'+' '.join(point(*p) for p in ring)+'Z' for ring in rings)


# A wide monoline caption, independent of installed fonts.
CAPTION = {
    'S': 'M10 1H1V5H10V9H0', 'T': 'M0 1H10M5 1V9',
    'R': 'M1 9V1H9L10 3 9 5H1M6 5L10 9', 'I': 'M2 1V9',
    'N': 'M1 9V1L10 9V1', 'G': 'M10 1H2L0 3V7L2 9H10V5H6',
    'F': 'M1 9V1H10M1 5H8', 'O': 'M2 1H8L10 3V7L8 9H2L0 7V3Z',
    'M': 'M0 9V1L5 7 10 1V9', 'H': 'M1 1V9M10 1V9M1 5H10',
    'E': 'M10 1H1V9H10M1 5H8', 'A': 'M0 9L5 1 10 9M2 6H8',
}


def caption(x, y, scale):
    paths = []
    for row, word in enumerate(('STRINGS', 'FROM THE', 'STARS')):
        advances = [4 if c == 'I' else 6 if c == ' ' else 13 for c in word]
        left = (97-sum(advances))/2
        for c, advance in zip(word, advances):
            if c != ' ':
                paths.append(f'<path transform="translate({left} {row*14})" d="{CAPTION[c]}"/>')
            left += advance
    return (f'<g id="caption" transform="translate({x} {y}) scale({scale})" '
            'fill="none" stroke-linejoin="round" stroke-linecap="square">'
            f'<g stroke="white" stroke-width="5">{"".join(paths)}</g>'
            f'<g stroke="#191224" stroke-width="1.5">{"".join(paths)}</g></g>')


SHADOW = """<defs>
<filter id="shadow" x="-10%" y="-10%" width="120%" height="125%" color-interpolation-filters="sRGB">
  <feGaussianBlur in="SourceAlpha" stdDeviation="3.5"/>
  <feOffset dx="5" dy="7"/>
  <feComponentTransfer><feFuncA type="linear" slope=".5"/></feComponentTransfer>
  <feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>
</defs>"""


def build(key):
    title, width, height, boxes = LAYOUT[key]
    elements = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{title}">',
        f'<title>{title}</title>', SHADOW,
        '<g id="title" filter="url(#shadow)" fill-rule="evenodd" stroke-linejoin="round">'
    ]
    for i, (ch, box) in enumerate(zip(title.replace(' ', ''), boxes, strict=True)):
        paths = [(ink, path_data(rings, box)) for ink, rings in layers(ch, i)]
        border = 4 if key == 'en' and 7 <= i < 14 else 9
        elements.append(f'<g id="{key}-{i+1}" data-letter="{ch}">')
        elements.append(f'<g fill="white" stroke="white" stroke-width="{border}">')
        elements.extend(f'<path d="{d}"/>' for _, d in paths)
        elements.append('</g>')
        elements.extend(f'<path fill="{ink}" d="{d}"/>' for ink, d in paths)
        elements.append('</g>')
    elements.append('</g>')
    if key == 'zh':
        elements.append(caption(635, 112, 1.11))
    if key == 'ja':
        elements.append(caption(615, 24, 1.13))
    elements.append('</svg>')
    return ('\n'.join(elements)+'\n').encode('utf-8')


if __name__ == '__main__':
    with ZipFile(OUT/'star-strings-logos-svg.zip', 'w') as archive:
        for language in LAYOUT:
            name = f'star-strings-{language}.svg'
            data = build(language)
            (OUT/name).write_bytes(data)
            archive.writestr(ZipInfo(name), data, compress_type=ZIP_DEFLATED)
