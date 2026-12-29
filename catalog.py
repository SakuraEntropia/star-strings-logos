"""Build the country index, the GitHub contact sheet and the offline ZIP browser."""
import csv
import json
from itertools import groupby
from pathlib import Path

from localizations import EDITIONS, svg_path

ROOT = Path(__file__).resolve().parent


def read_regions():
    regions = []
    with (ROOT / 'regions.tsv').open(encoding='utf-8', newline='') as file:
        for area, code, zh, en, languages in list(csv.reader(file, delimiter='\t'))[1:]:
            tags = languages.split()
            if not tags or any(tag not in EDITIONS for tag in tags):
                raise ValueError(f'Invalid edition for {code}')
            regions.append([area, code, zh, en, tags])
    if len({r[1] for r in regions}) != len(regions):
        raise ValueError('Duplicate region code')
    return regions


def link(tag, text):
    return f'[{text}]({svg_path(tag).as_posix()})'


def region_index(regions):
    rows = [
        '# 按国家和地区查找', '',
        '[预览全部字标](GALLERY.md) · [下载离线版](star-strings-logos-svg.zip) · [返回首页](README.md)', '',
        f'这里有 {len(regions)} 个检索入口。按 Ctrl+F 或 ⌘F 搜中文名、英文名或地区代码，点击语言名打开对应的 SVG。', '',
        '表中列出可供项目选用的字标。同一语言的不同地区可共用一个文件。部分地区只列出通用语，条目不代表当地全部语言或官方译名。', '',
    ]
    for name, entries in groupby(regions, key=lambda r: r[0]):
        rows += [f'## {name}', '', '| 地区 | English | 代码 | SVG |', '| --- | --- | --- | --- |']
        for _, code, zh, en, tags in entries:
            links = ' · '.join(link(tag, EDITIONS[tag][1]) for tag in tags)
            rows.append(f'| {zh} | {en} | `{code}` | {links} |')
        rows += ['']
    return '\n'.join(rows).encode('utf-8')


def gallery():
    rows = [
        '# Strings from the Stars', '',
        '[按国家和地区查找](REGIONS.md) · [下载离线版](star-strings-logos-svg.zip) · [返回首页](README.md)', '',
        f'共 {len(EDITIONS)} 款。点击图片或标题打开 SVG。下列译名为本项目创作，部分文字尚待母语校对。', '',
        '| 字标 | 字标 |', '| --- | --- |',
    ]
    cells = []
    for tag, (name, zh, title) in EDITIONS.items():
        image = f'![{title}]({svg_path(tag).as_posix()})'
        desc = name if name == zh else f'{zh} · {name}'
        cells.append(f'{link(tag, image)}<br>**{desc}** · `{tag}`<br>{link(tag, title)}')
    if len(cells) % 2:
        cells.append('')
    for i in range(0, len(cells), 2):
        rows.append(f'| {cells[i]} | {cells[i+1]} |')
    return ('\n'.join(rows)+'\n').encode('utf-8')


def offline(regions):
    items = [[tag, *info, svg_path(tag).name] for tag, info in EDITIONS.items()]
    payload = json.dumps([items, regions], ensure_ascii=False, separators=(',', ':'))
    template = (ROOT/'tools'/'gallery.html').read_text(encoding='utf-8')
    return template.replace('/* CATALOG */', payload.replace('<', r'\u003c')).encode('utf-8')
