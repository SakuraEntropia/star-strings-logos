"""Build editable title marks and their reproducible SVG archive."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

from catalog import gallery, offline, read_regions, region_index
from localizations import CORE, EDITIONS, svg_path
from world_lettering import render

OUT = Path(__file__).resolve().parent
P, L, D = '#6944BD', '#A080E7', '#352052'


# Each line is a stroke or a folded face. A slash introduces a counter.
# Coordinates are in the glyph's own 100-unit drafting square.
CHINESE = {
    '來': """
    L 29,29 38,34 28,51 14,64 7,57 20,45
    D 28,42 42,51 37,58 23,49
    L 69,26 79,30 70,47 60,57 55,51
    D 71,38 93,51 88,59 66,46
    L 46,44 54,58 32,80 7,93 3,84 30,66
    P 40,4 57,2 56,49 73,63 98,74 93,87 73,77 56,63 53,99 41,98 46,49
    D 12,17 57,15 90,8 88,22 43,28 8,30""",
    '樂': """
    L 16,5 24,9 14,23 23,22 29,15 34,20 18,39 27,37 26,32 31,30 36,44 29,47 28,44 5,48 4,41 16,29 5,30 4,24
    P 78,4 86,8 77,21 85,20 91,13 97,17 81,37 91,35 89,30 94,28 99,43 92,45 91,42 67,47 66,40 79,27 68,29 67,22
    D 35,14 44,11 48,2 57,4 54,10 64,9 65,45 36,48 / 43,19 57,17 57,24 43,25 / 43,32 57,31 57,38 43,40
    L 46,60 52,69 30,87 9,95 4,86 26,75
    D 62,61 79,72 98,79 91,91 74,82 54,67
    P 7,56 47,53 94,49 96,61 10,67
    P 44,45 57,44 56,96 44,100 39,95 45,89""",
    '来': """
    L 20,32 28,27 40,41 32,47
    L 70,25 81,31 67,46 60,42
    L 46,49 54,58 34,79 11,94 6,84 28,68
    P 53,49 72,66 95,76 91,89 71,78 47,58
    P 42,4 57,3 56,54 54,99 42,98 45,50
    D 16,15 57,14 86,9 84,21 47,25 14,26
    P 8,49 48,47 94,44 93,56 11,61""",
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
    'C': """
    P 8,16 24,6 94,1 90,34 73,36 68,21 32,28 29,76 70,74 74,59 92,62 88,91 26,98 4,81
    L 8,16 24,6 94,1 68,21 32,28
    D 29,76 70,74 74,59 92,62 88,91 26,98""",
    'D': """
    P 5,3 70,8 96,25 91,77 65,98 10,92 / 33,23 60,26 71,35 68,66 57,76 32,72
    L 5,3 70,8 60,26 33,23 32,72 10,92
    D 32,72 57,76 68,66 91,77 65,98 10,92""",
    'L': """
    P 5,6 40,1 33,76 73,71 79,53 94,55 93,92 10,99
    L 33,76 73,71 79,53 94,55 93,92 10,99""",
    'V': """
    P 2,9 29,2 50,68 72,6 98,3 62,94 39,99
    L 50,68 72,6 98,3 62,94 39,99""",
    'U': """
    P 4,6 32,2 29,72 45,80 65,72 70,10 94,5 89,83 42,99 9,84
    D 65,72 70,10 94,5 89,83 42,99""",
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



# Draw whole Hangul syllable blocks so the final consonants retain their space.
HANGUL = {
    '별': """
    P 6,7 19,5 20,19 40,18 40,6 52,4 55,46 8,50 / 20,29 41,27 42,37 21,39
    L 6,7 19,5 21,39 8,50
    D 59,15 87,11 86,22 61,25
    D 59,32 85,29 85,40 61,42
    P 78,2 94,1 91,48 79,50
    L 18,55 90,51 88,77 34,81 34,89 94,84 92,95 20,100 19,73 75,69 75,63 20,67
    P 19,73 34,81 34,89 94,84 92,95 20,100""",
    '에': """
    P 4,32 18,15 35,13 46,26 45,64 35,80 16,82 4,67 / 17,34 26,26 34,30 34,61 28,69 18,65
    L 4,32 18,15 35,13 46,26 34,30 26,26 17,34
    D 51,41 66,36 66,51 52,53
    L 57,9 71,5 70,90 56,94
    P 79,5 96,1 92,98 80,95""",
    '서': """
    P 31,9 49,15 35,58 12,86 3,79 22,47
    L 34,39 63,68 57,80 28,54
    D 48,36 88,30 85,45 51,50
    P 78,5 95,2 91,99 77,95""",
    '온': """
    P 23,10 40,3 70,5 82,15 77,34 62,43 32,40 19,29 / 36,16 57,13 67,19 63,29 42,31 33,25
    L 23,10 40,3 70,5 82,15 67,19 57,13 36,16
    D 44,40 58,38 57,59 43,60
    P 3,56 59,51 96,51 93,64 7,68
    L 15,73 31,69 32,86 89,81 93,95 17,99""",
    '현': """
    D 17,4 47,2 49,10 18,13
    L 3,18 60,13 57,24 5,29
    P 11,40 24,29 44,27 56,36 55,51 42,62 21,63 10,54 / 23,43 30,37 42,38 44,46 38,52 26,53
    L 12,40 24,29 44,27 56,36 42,38 30,37 23,43
    D 61,23 84,19 83,31 62,33
    D 60,45 86,40 84,51 62,55
    P 78,4 94,1 91,72 77,75
    P 17,70 32,66 33,85 93,80 92,94 19,98""",
    '악': """
    P 5,19 23,6 44,7 59,20 56,40 42,53 19,54 6,42 / 20,23 29,17 42,20 44,33 35,42 23,40
    L 5,19 23,6 44,7 59,20 42,20 29,17 20,23
    L 66,5 81,2 80,55 66,57
    D 75,24 98,19 98,33 77,36
    P 16,64 83,59 80,98 66,96 68,72 19,78""",
}

# Homoglyphs retain their Cyrillic character and share the same outlines.
CYRILLIC = {
    'С': LATIN['C'], 'Т': LATIN['T'], 'Н': LATIN['H'], 'О': LATIN['O'],
    'Р': """
    P 5,7 72,1 96,17 86,52 64,62 34,62 34,93 8,99 11,22 3,22 / 35,24 64,19 71,27 64,41 34,43
    D 5,7 72,1 96,17 64,19 35,24 11,22 3,22
    L 34,43 64,41 86,52 64,62 34,62""",
    'У': """
    L 3,8 29,3 57,43 48,60 27,48
    P 73,5 98,2 67,68 42,97 13,93 14,78 32,76 50,48""",
    'Ы': """
    P 4,6 23,2 23,36 49,39 64,55 58,86 43,96 7,93 / 24,55 41,56 46,64 41,76 24,75
    L 4,6 23,2 23,36 24,55 24,75 7,93
    D 73,7 96,4 91,96 72,99""",
    'З': """
    P 5,11 70,2 92,15 84,40 67,48 95,57 89,84 68,97 12,92 3,66 25,63 31,76 62,77 68,61 35,58 36,43 61,37 65,21 29,24 24,36 7,35
    L 5,11 70,2 92,15 65,21 29,24 24,36 7,35
    D 35,58 36,43 61,37 67,48 95,57 68,61""",
    'В': """
    P 6,6 73,2 91,17 83,42 70,49 94,56 90,83 72,94 7,98 / 31,22 59,19 65,26 58,38 30,41 / 30,58 65,57 68,70 59,78 31,79
    L 6,6 31,22 30,41 30,58 31,79 7,98
    D 30,41 58,38 70,49 94,56 65,57 30,58""",
    'Ё': """
    P 9,21 93,25 89,42 34,39 35,53 75,51 78,66 33,68 32,81 95,76 96,92 12,99
    L 9,21 34,39 33,68 32,81 12,99
    D 17,2 38,4 36,16 19,15
    L 60,2 82,0 79,17 59,15""",
    'Д': """
    P 5,74 14,73 24,52 27,7 84,2 86,70 97,71 94,97 78,99 75,86 23,89 21,99 4,98 / 35,73 44,55 48,24 63,23 66,71
    L 14,73 24,52 27,7 48,24 44,55 35,73
    D 5,74 66,71 97,71 94,97 78,99 75,86 23,89 21,99 4,98""",
}


# x, y, width, height, horizontal shear at the baseline.
ENGLISH_TITLE = 'Strings from the Stars'
SIGNATURE = ('STRINGS', 'FROM THE', 'STARS')
assert ' '.join(SIGNATURE) == ENGLISH_TITLE.upper()
LAYOUT = {
    'zh': ('来自星星的弦乐', 787, 480, [
        (0,3,204,230,0), (202,76,117,145,-4), (304,13,185,201,6),
        (470,35,169,180,-4), (89,254,157,166,5),
        (247,226,201,232,-6), (454,229,208,215,4)]),
    'zh-Hant': ('來自星星的弦樂', 787, 488, [
        (10,3,195,230,0), (205,76,114,145,-4), (304,13,185,201,6),
        (470,35,169,180,-4), (74,254,157,166,5),
        (232,226,201,232,-6), (455,229,220,232,3)]),
    'ja': ('スターストリングスより', 880, 430, [
        (9,23,185,195,-7), (165,26,179,185,4), (335,22,116,179,-12),
        (435,15,169,199,-6), (607,90,174,115,4),
        (69,215,166,178,-2), (223,203,156,183,5),
        (369,214,155,181,-6), (526,207,171,189,0),
        (683,232,95,110,2), (778,228,88,118,-2)]),
    'ko': ('별에서 온 현악', 774, 470, [
        (6,7,218,220,-3), (226,39,176,171,3), (404,18,184,198,-4),
        (66,251,162,164,-3), (249,227,209,221,4), (455,220,217,217,-2)]),
    'ru': ('СТРУНЫ СО ЗВЁЗД', 892, 428, [
        (11,20,115,176,-3), (125,11,108,178,5), (239,22,104,168,-3),
        (344,9,106,183,1), (452,26,103,161,-4), (554,18,129,178,2),
        (719,105,69,79,-1), (789,100,71,81,3),
        (82,218,129,182,3), (216,210,125,191,-4), (339,210,122,181,3),
        (463,209,131,183,2), (597,204,153,192,-4)]),
    'en': (ENGLISH_TITLE.upper(), 879, 398, [
        (11,16,118,167,-2), (126,10,111,172,4), (240,24,102,164,-5),
        (342,30,58,143,3), (402,13,104,168,1), (504,25,109,154,2),
        (613,11,109,161,-3),
        (726,62,30,44,1), (760,60,31,44,0), (794,61,30,44,0), (827,60,34,44,0),
        (741,111,31,44,0), (776,110,32,44,0), (811,111,32,44,0),
        (107,192,131,171,2), (238,187,133,179,-4), (365,185,138,190,2),
        (506,184,130,178,3), (642,178,127,174,0)]),
}


# The French acute accent sits above the cap height.
LATIN['É'] = LATIN['E'] + '\nL 27,-6 59,-26 76,-16 42,-3'
LOCALIZED = {
    'de': ('SAITEN', 'VON DEN', 'STERNEN'),
    'it': ('CORDE', 'DALLE', 'STELLE'),
    'fr': ('CORDES', 'VENUES DES', 'ÉTOILES'),
    'es': ('CUERDAS', 'DE LAS', 'ESTRELLAS'),
}


def fit_word(word, left, top, width, height):
    # Give narrow letters smaller cells, and keep an optical gap between words.
    weights = [dict(I=.56, L=.86, M=1.15).get(ch, 1) if ch != ' ' else .68 for ch in word]
    unit = width / sum(weights)
    boxes = []
    for i, (ch, weight) in enumerate(zip(word, weights)):
        if ch != ' ':
            dy = (0, -.04, .035, -.02, .045, .01, -.025)[i % 7] * height
            shear = (-.03, .025, -.015, .02)[i % 4] * unit
            boxes.append((left, top + dy, unit * weight, height - dy/2, shear))
        left += unit * weight
    return boxes


for locale, (first, link, last) in LOCALIZED.items():
    boxes = fit_word(first, 14, 20, 609, 165)
    boxes += fit_word(link, 630, 117, 232, 59)
    boxes += fit_word(last, 69, 237 if locale == 'fr' else 202, 775, 168)
    LAYOUT[locale] = (' '.join(LOCALIZED[locale]), 883, 435 if locale == 'fr' else 398, boxes)


GLYPHS = CHINESE | LATIN | HANGUL | CYRILLIC


def layers(ch, index, key, small):
    if ch in KANA:
        for ink, *rings in KANA[ch]:
            if ch == "ス" and index == 3:
                ink = D if ink == L else P
            yield ink, rings
        return
    drawing = GLYPHS[ch]
    for line in drawing.strip().splitlines():
        ink, coords = line.split(maxsplit=1)
        color = {'P': P, 'L': L, 'D': D}[ink]
        if ch == '星' and index == 3:
            color = {P: D, L: P, D: L}[color]
        if ch == 'S' and index in (6, 14):
            color = {P: L, L: P, D: P}[color]
        if ch == 'T' and (index == 15 or (key in LOCALIZED and index > 6)):
            color = D if ink == 'L' else P
        if key in LOCALIZED and ch in ('E', 'É', 'O'):
            color = L if ink == 'L' or (ch == 'E' and index % 3 == 1) else P
        if small:
            color = D
        yield color, [[tuple(map(int, p.split(','))) for p in ring.split()]
                      for ring in coords.split('/')]


def path_data(rings, box):
    x, y, width, height, shear = box

    def point(u, v):
        return f'{x+(width*u+shear*v)/100:.2f},{y+height*v/100:.2f}'

    return ' '.join('M'+' '.join(point(*p) for p in ring)+'Z' for ring in rings)


# Geometric sans for the small English signature. Widths measure the
# centerlines, so even the narrow I gets the same space on either side.
CAPTION = {
    'C': (11, 'M10.6 1.6C7 -1.7 0 -.1 0 5C0 10.1 7 11.7 10.6 8.4'),
    'L': (9, 'M0 0V10H9'),
    'V': (12, 'M0 0L5.7 10H6.3L12 0'),
    'B': (10, 'M0 0H6.5C10.4 0 10.4 4.8 6.5 4.8H0V0ZM0 4.8H6.8C11 4.8 11 10 6.8 10H0Z'),
    'D': (11, 'M0 0H5C13 0 13 10 5 10H0Z'),
    'Z': (10, 'M0 0H10L0 10H10'),
    'U': (10, 'M0 0V5.7C0 11.7 10 11.7 10 5.7V0'),
    'S': (10, 'M9.6 1.4C7.8 -.5 .3 -.7 .3 2.6C.3 6.1 10 3.4 10 7.2C10 10.7 2 10.8 0 8.4'),
    'T': (10, 'M0 0H10M5 0V10'),
    'R': (10, 'M0 10V0H6.3C11 0 11 5.6 6.3 5.6H0M6.1 5.9L10 10'),
    'I': (0, 'M0 0V10'),
    'N': (10, 'M0 10V0.2H0.35L9.65 9.8H10V0'),
    'G': (11, 'M10.3 1.4C7 -1.4 0 -.3 0 5C0 10.3 7 11.3 11 8.6V5.5H6.5'),
    'F': (9, 'M0 10V0H9M0 5H7.5'),
    'O': (12, 'M0 5C0 -1.85 12 -1.85 12 5C12 11.85 0 11.85 0 5Z'),
    'M': (12, 'M0 10V0.2H0.35L6 7 11.65 0.2H12V10'),
    'H': (10, 'M0 0V10M10 0V10M0 5H10'),
    'E': (9, 'M9 0H0V10H9M0 5H7.5'),
    'A': (12, 'M0 10L5.7 0H6.3L12 10M2.35 6.6H9.65'),
}


def caption(cx, y, scale, lines=SIGNATURE):
    rows = []
    for row, line in enumerate(lines):
        # Tighten the long middle line and open the last line slightly.
        tracking = (4.4, 4, 4.8)[row]
        glyphs = []
        x = 0
        for pos, ch in enumerate(line):
            if ch == ' ':
                x += 10 if len(lines) == 1 else 5.5
                continue
            if line[pos-1:pos+1] == 'TA':
                x -= 2.4
            width, d = CAPTION[ch]
            glyphs.append(f'<path transform="translate({x:.2f} 0)" d="{d}"/>')
            x += width + tracking
        left = -(x - tracking) / 2
        rows.append(f'<g transform="translate({left:.2f} {row*16})">{"".join(glyphs)}</g>')
    outlines = '\n'.join(rows)
    return (f'<g id="caption" transform="translate({cx} {y}) scale({scale})" '
            f'aria-label="{" ".join(lines)}" fill="none" stroke-linecap="square">'
            f'<g stroke="white" stroke-width="6" stroke-linejoin="round">{outlines}</g>'
            f'<g stroke="#171120" stroke-width="1.9">{outlines}</g></g>')


SHADOW = """<defs>
<filter id="shadow" x="-10%" y="-10%" width="120%" height="125%" color-interpolation-filters="sRGB">
  <feGaussianBlur in="SourceAlpha" stdDeviation="3.5"/>
  <feOffset dx="5" dy="7"/>
  <feComponentTransfer><feFuncA type="linear" slope=".5"/></feComponentTransfer>
  <feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>
</defs>"""


def build(key):
    if key not in CORE:
        return render(key, GLYPHS, {'P': P, 'L': L, 'D': D}, caption, SHADOW)
    title, width, height, boxes = LAYOUT[key]
    label = title
    elements = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{label}">',
        f'<title>{label}</title>', SHADOW,
        '<g id="title" filter="url(#shadow)" fill-rule="evenodd" stroke-linejoin="round">'
    ]
    for i, (ch, box) in enumerate(zip(title.replace(' ', ''), boxes, strict=True)):
        small = (ch in LATIN or ch in CYRILLIC) and box[3] < 90
        paths = [(ink, path_data(rings, box)) for ink, rings in layers(ch, i, key, small)]
        border = 5 if small else 9
        elements.append(f'<g id="{key}-{i+1}" data-letter="{ch}">')
        elements.append(f'<g fill="white" stroke="white" stroke-width="{border}">')
        elements.extend(f'<path d="{d}"/>' for _, d in paths)
        elements.append('</g>')
        elements.extend(f'<path fill="{ink}" d="{d}"/>' for ink, d in paths)
        elements.append('</g>')
    elements.append('</g>')
    if key in ('zh', 'zh-Hant'):
        elements.append(caption(709, 102, 1.37))
    if key == 'ko':
        elements.append(caption(676, 86, 1.58))
    if key == 'ru':
        elements.append(caption(788, 19, 1.55))
    if key == 'ja':
        elements.append(caption(691, 17, 1.46))
    if key in LOCALIZED:
        elements.append(caption(745, 31, 1.58))
    elements.append('</svg>')
    return ('\n'.join(elements)+'\n').encode('utf-8')


def main():
    files = {svg_path(key): build(key) for key in EDITIONS}
    regions = read_regions()
    (OUT / 'languages').mkdir(exist_ok=True)
    (OUT / 'GALLERY.md').write_bytes(gallery())
    (OUT / 'REGIONS.md').write_bytes(region_index(regions))
    with ZipFile(OUT/'star-strings-logos-svg.zip', 'w') as archive:
        for path, data in files.items():
            (OUT/path).write_bytes(data)
            archive.writestr(ZipInfo(path.name), data, compress_type=ZIP_DEFLATED)
        archive.writestr(ZipInfo('index.html'), offline(regions), compress_type=ZIP_DEFLATED)


if __name__ == '__main__':
    main()
