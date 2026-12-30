# 适用于 RPG Maker MV 和 MZ 的 100 个免费图标

[English](ICONSET.md) · [Deutsch](ICONSET.de.md) · [Español](ICONSET.es.md) · [Bahasa Indonesia](ICONSET.id.md) · [日本語](ICONSET.ja.md) · [Português (Brasil)](ICONSET.pt-BR.md) · [ไทย](ICONSET.th.md) · 简体中文

[<img src="showcase/seo-gyeongmin.png" width="64" height="64" alt="Seo Gyeongmin">](https://www.youtube.com/watch?v=vmly34p7kMA&t=42s) **Seo Gyeongmin (서경민)** · [ReSeorch.AI](https://reseorch-ai.com/en/) · Hardcoal Games

**需要配套菜单？** [对比免费与付费配色](README.md#world-pixel-ui-bundle)或[查看各完整素材包](ICONS.zh-Hans.md)。

[![观看四个使用不同图标、边框和吉祥物的实机物品栏菜单](showcase/World-Pixel-UI.gif)](showcase/README.md)

[**打包下载全部 100 个图标 ZIP ↓**](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.2.0/100-free-rpg-maker-icons.zip) · [七款免费窗口皮肤](RPG-MAKER.zh-Hans.md) · [浏览全部示例](README.zh-Hans.md)

ZIP 内含 `IconSet.png`、CSV 索引以及八个免费示例的许可证。第一个格子为空，ID 1–100 各对应一个不同图标。The free art is under [CC BY 4.0](LICENSE.md). Use it, change it and share it, also commercially, with this credit: "Pixel UI by Gyeongmin Seo (Hardcoal Games), CC BY 4.0".

## 查找单个图标

在浏览器中[按名称或图集 ID 搜索](https://agents.reseorch-ai.com/pixel-hotbar#23,14,17,15,22,24)。试试输入 `23` 查找帆船。**Export Godot scene** 会一并打包所选 PNG 与许可证。[离线选择器](HOTBAR.zh-Hans.md#make-your-own-bar)

[**按图片挑选 100 张 PNG 之一**](ICONS.zh-Hans.md)并保存为原始尺寸。

[**查看带编号的全部 100 个图标**](pixel-icon-guide.pdf) · [下载单页 PDF](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/pixel-icon-guide.pdf)

在阅读器中打开 PDF 并点击图片即可下载原始 PNG。印度和复古原图为 16 × 16，其余六套为 32 × 32。每一行都附有该套素材的许可证链接。

如需 JSON 结果，可按 [food](https://agents.reseorch-ai.com/api/products?q=food%20icons&max_usd=0)、[Mexican sugar skull](https://agents.reseorch-ai.com/api/products?q=Mexican%20sugar%20skull&max_usd=0) 或 [icon 32](https://agents.reseorch-ai.com/api/products?q=icon%2032&max_usd=0) 搜索。`icon_matches` 中的每条结果都包含原始 PNG 链接、文件大小、校验和、许可证及独立图集 ID。

## 使用图集

**从空数据库开始？** 备份 `img/system/IconSet.png`，放入新图集并重启测试即可。无需安装任何工具即可直接使用预制图集。

**已有图标？** 保留你现有的图集。将 [Python 工具](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/join_icons.py)保存在 ZIP 旁，使用 Python 3.10 或更高版本，并将第一个路径改为你的游戏目录。

```sh
python -m pip install "Pillow>=9.1"
python join_icons.py --base "My Game/img/system/IconSet.png" 100-free-rpg-maker-icons.zip --out merged
```

## 在不改变现有 ID 的情况下添加图标

[下载 Python 工具](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/join_icons.py) · [阅读源码](join_icons.py)

保留物品已分配的图标。该工具会读取当前的 `IconSet.png`，在下方追加新行，并将合并后的图集和 ID 映射写入一个**新文件夹**。全过程在本地运行，不会改动原项目。

## 免费试用 12 个图标

将 [Wafu Teahouse](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/wafu-teahouse-ui-free-sample.zip) 和 `join_icons.py` 放在同一文件夹下，在此打开终端，使用 Python 3.10 或更高版本运行：

```sh
python -m pip install "Pillow>=9.1"
python join_icons.py --new wafu-teahouse-ui-free-sample.zip --out teahouse
```

打开 `teahouse/IconSet.png`。格子 0 保持空白，ID 1–12 为新图标。试用或空游戏请使用 `--new`，已有项目请从 `--base` 开始。

## 保留游戏原有图标

将第一个路径修改为你的项目图集，并按你想要的顺序添加任意数量的独立素材包。

```sh
python join_icons.py --base "My Game/img/system/IconSet.png" wafu-teahouse-ui-free-sample.zip age-of-sail-pixel-ui-free-sample.zip --out combined
```

如果原图集有 20 行，ID 0–319 会保留原有图像，两个示例将新增 ID 320–343。

1. 查看 `combined/ids.csv` 中的源编号、文件名和新 ID。对于图集而言，旧 ID 为其在输入图集中的位置。
2. 在项目外备份原图集，并在游戏 `img/system` 文件夹的副本中测试新的 `IconSet.png`。
3. 重启测试运行，先检查一个熟悉物品，再将一个新 ID 分配给测试物品。

### 六个各含 12 个图标的免费 ZIP

[Wafu Teahouse](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/wafu-teahouse-ui-free-sample.zip) · [Age of Sail](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/age-of-sail-pixel-ui-free-sample.zip) · [China Festival](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/china-festival-pixel-ui-free-sample.zip) · [Thai Night Market](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/thai-night-market-ui-free-sample.zip) · [Pasar Malam](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/indonesia-pasar-malam-ui-free-sample.zip) · [Día de Muertos](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/dia-de-muertos-pixel-ui-free-sample.zip)

### 使用完整图集

[Retro Pixel Icon Set · $2](https://reseorchai.gumroad.com/l/maker-iconset-48?utm_source=github&utm_medium=guide&utm_campaign=iconset) 包含 Fantasy 和 Amber 两种配色的 48 个设计。传入 ZIP 可使用 Fantasy，或传入解压后的 `IconSet_amber.png` 使用 Amber，也可以两者同时传入。

同一套素材也在 [BOOTH 以 ¥250 发售](https://booth.pm/ja/items/9376250)。免费 ID 85–100 与其中 16 个 Amber 图标完全一致，仅顺序不同。如果只需要这 16 个图标，免费图集已经包含。替换现有图集前请先核对格子 ID。

```sh
python join_icons.py --base "My Game/img/system/IconSet.png" maker-iconset-48.zip --out retro
```

完整图集会保留其填充结构。在 20 行的基础图集上，由于输入图集的格子 0 为空，首个设计会落在 321。请查阅映射文件确认每个可见图标的新位置。

#### 16 个共享图标的独立图集 ID

Free sheet ID 是免费 `IconSet.png` 上的格子编号。Amber ID 是独立 `IconSet_amber.png` 上的格子编号。两者均不是 `join_icons.py` 追加行后的最终 ID。

| Free sheet ID | Amber ID | Icon |
|---|---|---|
| 85 | 48 | <img src="samples/retro-pixel-ui/sprites/amber/icons/arrow_down.png" width="32" alt=""> arrow_down |
| 86 | 45 | <img src="samples/retro-pixel-ui/sprites/amber/icons/arrow_left.png" width="32" alt=""> arrow_left |
| 87 | 46 | <img src="samples/retro-pixel-ui/sprites/amber/icons/arrow_right.png" width="32" alt=""> arrow_right |
| 88 | 47 | <img src="samples/retro-pixel-ui/sprites/amber/icons/arrow_up.png" width="32" alt=""> arrow_up |
| 89 | 21 | <img src="samples/retro-pixel-ui/sprites/amber/icons/bag.png" width="32" alt=""> bag |
| 90 | 16 | <img src="samples/retro-pixel-ui/sprites/amber/icons/bomb.png" width="32" alt=""> bomb |
| 91 | 20 | <img src="samples/retro-pixel-ui/sprites/amber/icons/book.png" width="32" alt=""> book |
| 92 | 3 | <img src="samples/retro-pixel-ui/sprites/amber/icons/bow.png" width="32" alt=""> bow |
| 93 | 34 | <img src="samples/retro-pixel-ui/sprites/amber/icons/chat.png" width="32" alt=""> chat |
| 94 | 41 | <img src="samples/retro-pixel-ui/sprites/amber/icons/check.png" width="32" alt=""> check |
| 95 | 8 | <img src="samples/retro-pixel-ui/sprites/amber/icons/chest.png" width="32" alt=""> chest |
| 96 | 36 | <img src="samples/retro-pixel-ui/sprites/amber/icons/clock.png" width="32" alt=""> clock |
| 97 | 9 | <img src="samples/retro-pixel-ui/sprites/amber/icons/coin.png" width="32" alt=""> coin |
| 98 | 18 | <img src="samples/retro-pixel-ui/sprites/amber/icons/compass.png" width="32" alt=""> compass |
| 99 | 42 | <img src="samples/retro-pixel-ui/sprites/amber/icons/cross.png" width="32" alt=""> cross |
| 100 | 37 | <img src="samples/retro-pixel-ui/sprites/amber/icons/flag.png" width="32" alt=""> flag |

## 文件格式与自动化

- 标准宽度 512px、16 列 × 32px 方格的图集。工具将输出高度上限设为 8192px。自定义网格需要调整布局。
- 每个 ZIP 会读取一张 `IconSet.png`，若不存在则读取 `sprites/icons/` 中的 PNG。请先解压外层合集包。若 ZIP 内含多张图集，请直接传入单个 PNG。
- 对于散装图标，可传入包含 32×32 或 16×16 PNG 的文件夹，文件将按名称顺序载入。小尺寸图标采用最近邻插值放大。
- 将 `--out combined` 替换为 `--dry-run`，可在不创建文件的情况下将 JSON 输出至 stdout。正常运行会将同一份映射保存至 `ids.json`，并附带基础图集和输出文件的哈希值。源编号从 1 开始，空白单元格不写入映射。
- 每次运行都需要一个新的目标文件夹。如需更改选择，请基于原始基础图集重新运行。工具会在单次运行内检查完全相同的输入文件，不会在前次合并的结果中查重。

我们已将 RPG Maker MV 的图标绘制结果与 64 个现有格子及全部 100 个新图标的原始像素进行对比测试。另一次测试涵盖了来自混合素材包的 386 个新增图标。对于 MZ，请确认你的 [IconSet.png](https://rpgmakerofficial.com/product/MZ_help-en/01_11_01.html) 使用上述网格规范。我们的运行时测试仅覆盖了 MV。

请保留每项素材的原始许可证，并按对应条款在游戏中使用合并后的美术资源。请勿将包含受限素材的合并图集上传至公共仓库。
