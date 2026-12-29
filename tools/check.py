"""Check project data, generated SVGs and the contents of the offline archive."""
import sys
import unicodedata
from pathlib import Path
from xml.etree import ElementTree
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from build_hand_drawn import ENGLISH_TITLE, build  # noqa: E402
from catalog import gallery, offline, read_regions, region_index  # noqa: E402
from localizations import EDITIONS, SHAPED, full_title, svg_path  # noqa: E402
from world_lettering import upper  # noqa: E402


def check_logo(key, data):
    root = ElementTree.fromstring(data)
    expected = EDITIONS[key][2]
    if key not in SHAPED:
        expected = upper(key, expected)
    assert root.get('aria-label') == expected, (key, expected)
    assert root.findtext('{*}title') == expected, key
    assert root.get('viewBox') == f"0 0 {root.get('width')} {root.get('height')}", key
    palette = {el.get('fill') for el in root.iter()}
    assert {'#6944BD', '#A080E7', '#352052'} <= palette, key
    ids = [e.get('id') for e in root.iter() if 'id' in e.attrib]
    assert len(ids) == len(set(ids)), key
    assert not any(e.tag.split('}')[-1] in ('image','text','script','foreignObject')
                   for e in root.iter()), key
    caption = root.find('.//*[@id="caption"]')
    if key == 'en':
        assert expected == ENGLISH_TITLE.upper()
    else:
        assert caption is not None and caption.get('aria-label') == ENGLISH_TITLE.upper(), key
    if key in SHAPED:
        actual = full_title(key, [e.get('data-line') for e in root.iter() if 'data-line' in e.attrib])
    else:
        actual = ''.join(e.get('data-letter', '') for e in root.iter())
        expected = expected.replace(' ', '')
    assert unicodedata.normalize('NFC',actual) == expected, (key, actual, expected)


def main():
    regions = read_regions()
    assert {key for *_, tags in regions for key in tags} == EDITIONS.keys()
    assert all(len(tags) == len(set(tags)) for *_, tags in regions)
    assert (ROOT/'GALLERY.md').read_bytes() == gallery()
    assert (ROOT/'REGIONS.md').read_bytes() == region_index(regions)
    paths = {svg_path(k) for k in EDITIONS}
    assert {path.relative_to(ROOT) for path in ROOT.glob('**/star-strings-*.svg')} == paths
    designs = set()
    with ZipFile(ROOT/'star-strings-logos-svg.zip') as archive:
        assert archive.testzip() is None
        assert len(archive.namelist()) == len(paths)+1
        assert archive.read('index.html') == offline(regions)
        for key in EDITIONS:
            path = svg_path(key)
            data = (ROOT/path).read_bytes()
            assert build(key) == data == archive.read(path.name), key
            check_logo(key, data)
            artwork = tuple(el.get('d') for el in ElementTree.fromstring(data).iter() if 'd' in el.attrib)
            assert artwork and artwork not in designs, key
            designs.add(artwork)
    print(f'OK · {len(EDITIONS)} SVG · {len(regions)} regions · gallery · ZIP')


if __name__ == '__main__':
    main()
