# 来自星星的弦乐 / Strings from the Stars

[**下载 102 款 SVG 和离线预览**](star-strings-logos-svg.zip) · [**按国家和地区查找**](REGIONS.md) · [**预览全部字标**](GALLERY.md)

项目标准英文名统一为 **Strings from the Stars**。解压 ZIP，打开 `index.html` 即可搜索片名、地区或语言，切换深浅背景，放大查看和另存单款 SVG。所有字标均为透明背景的独立矢量文件，无需安装字体。

索引有 200 个国家和地区入口，涵盖 193 个联合国会员国及其他地区。多个地区可以共用同一款字标，多语地区可从多款中选择。部分条目仅列通用语。译名为同人项目选用，尚未逐一经过母语者审校。

## 项目主版与精选版本

| [简体中文](star-strings-zh.svg) | [繁體中文](star-strings-zh-Hant.svg) |
| --- | --- |
| ![来自星星的弦乐](star-strings-zh.svg) | ![來自星星的弦樂](star-strings-zh-Hant.svg) |
| [日本語](star-strings-ja.svg) | [English · 项目英文名](star-strings-en.svg) |
| ![スターストリングスより](star-strings-ja.svg) | ![Strings from the Stars](star-strings-en.svg) |
| [Русский](star-strings-ru.svg) | [한국어](star-strings-ko.svg) |
| ![Струны со звёзд](star-strings-ru.svg) | ![별에서 온 현악](star-strings-ko.svg) |
| [Deutsch](star-strings-de.svg) | [Italiano](star-strings-it.svg) |
| ![Saiten von den Sternen](star-strings-de.svg) | ![Corde dalle stelle](star-strings-it.svg) |
| [Français](star-strings-fr.svg) | [Español](star-strings-es.svg) |
| ![Cordes venues des étoiles](star-strings-fr.svg) | ![Cuerdas de las estrellas](star-strings-es.svg) |

## 更多文字

| [葡萄牙语](languages/star-strings-pt.svg) | [阿拉伯语](languages/star-strings-ar.svg) |
| --- | --- |
| ![Cordas das estrelas](languages/star-strings-pt.svg) | ![أوتار من النجوم](languages/star-strings-ar.svg) |
| [泰语](languages/star-strings-th.svg) | [印地语](languages/star-strings-hi.svg) |
| ![สายพิณจากดวงดาว](languages/star-strings-th.svg) | ![सितारों से आए तार](languages/star-strings-hi.svg) |

[查看完整字标目录](GALLERY.md) · [打开国家和地区索引](REGIONS.md)

## 编辑与导出

主紫 `#6944BD`、浅紫 `#A080E7`、深紫 `#352052`。字标按字形 `data-letter` 或连写行 `data-line` 分组，白边在下层，彩色笔画在上层。标准英文小字位于 `caption` 组。

使用 Python 3.10 或更新版本运行以下命令。常规导出和检查仅需标准库，会重新生成 SVG、目录和 ZIP。要保留手工修改，请先另存 SVG，或直接修改生成源。

```sh
python3 build_hand_drawn.py
python3 tools/check.py
```

| 要修改的内容 | 源文件 |
| --- | --- |
| 原有八款及俄语、韩语的字形与位置 | [build_hand_drawn.py](build_hand_drawn.py) |
| 译名、分行、语言代码 | [localizations.py](localizations.py) |
| 扩展字母、重音、连写文字排版 | [world_lettering.py](world_lettering.py) |
| 国家和地区入口 | [regions.tsv](regions.tsv) |
| 离线预览模板和索引 | [tools/gallery.html](tools/gallery.html) · [catalog.py](catalog.py) |

### 更新连写文字

27 款字标使用 [Noto](https://notofonts.github.io/) 字体排字后提取的轮廓，做了折线化、切面分色与排版。字体采用 [SIL Open Font License 1.1](tools/OFL.txt)，仓库未附字体文件。原始字体文件名、校验值及已转换的标题轮廓见 [outlines.json](outlines.json)。

仅在改动 `SHAPED` 中的文字时需要重建这些轮廓。本次使用 Debian `fonts-noto-core 20201225-2`、`uharfbuzz 0.57.0`、`fonttools 4.61.1` 与 `shapely 2.2.0`。安装对应依赖后运行 `python3 tools/shape_titles.py /path/to/fonts/truetype/noto`，再执行常规导出与检查。

本组标题为同人短篇绘制，风格参考《来自深渊》的多语言标题设计，非官方标识。
