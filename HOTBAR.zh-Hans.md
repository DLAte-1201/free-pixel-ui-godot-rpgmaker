# 适用于 Godot 4 的免费像素快捷栏

[English](HOTBAR.md) · [Deutsch](HOTBAR.de.md) · [Español](HOTBAR.es.md) · [Bahasa Indonesia](HOTBAR.id.md) · [日本語](HOTBAR.ja.md) · [Português (Brasil)](HOTBAR.pt-BR.md) · [ไทย](HOTBAR.th.md) · 简体中文

[![Godot 中的六个物品栏格子。选中框依次经过航海补给、泰国夜市、日式茶屋和复古菜单。](previews/runtime/godot-hotbars.gif)](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.5.0/pixel-hotbars-godot.zip)

**[下载四个 Godot 场景](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.5.0/pixel-hotbars-godot.zip)** · [在线编辑快捷栏](https://agents.reseorch-ai.com/pixel-hotbar) · [离线选择器](#make-your-own-bar) · [浏览全部 100 个图标](ICONS.zh-Hans.md)

解压项目，导入 `project.godot` 并按 **F5**。点击格子或使用方向键移动，然后按 Space 或 Enter。金色边框标记当前选中项。选中物品后的逻辑由你的游戏自行决定。

## 在游戏中使用

将 `ui/panels/` 中的任意文件夹复制到你的 Godot 项目中。打开其中的 `Hotbar.tscn` 或将其作为 Control 的子节点添加。每个六格快捷栏的尺寸为 464 × 86 像素。请保持 `icons` 文件夹紧邻其旁。每个格子都是原生 Button，将它的 `pressed` 信号连接到你自己的物品逻辑即可。

| 文件夹 | 六个免费图标 | 可选完整版素材包 |
|---|---|---|
| sail · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#23,14,17,15,22,24) | 帆船、罗盘、海图、鹦鹉、望远镜、宝箱 | [Age of Sail](https://dlate-1201.itch.io/age-of-sail-pixel-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |
| thai · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#48,42,40,43,37,47) | 嘟嘟车、芒果糯米饭、大象、编织篮、船面、冰茶 | [Thai Night Market](https://reseorchai.gumroad.com/l/thai-night-market-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |
| wafu · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#8,2,5,6,12,3) | 纸灯笼、便当、锦鲤、招财猫、茶壶、团子 | [Wafu Teahouse](https://dlate-1201.itch.io/wafu-teahouse-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |
| retro · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#89,91,93,96,97,100) | 背包、书本、对话、时钟、金币、旗帜 | [Retro Pixel UI](https://dlate-1201.itch.io/retro-pixel-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |

示例项目无需任何插件或脚本即可运行。我们在 Godot 4.7.2 中录制了这 24 次选择操作，并为本页调整了循环时长。

<a id="make-your-own-bar"></a>

## 制作你自己的快捷栏

[在浏览器中构建快捷栏](https://agents.reseorch-ai.com/pixel-hotbar)。选择格子，点击图标并导出 ZIP。将 PixelHotbar 文件夹复制到你的 Godot 4.3+ 项目中。其中包含场景、你选中的 PNG 以及对应的许可证。文件在你的设备上本地生成，无需登录或上传。

**[获取离线选择器](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.5.0/pixel-ui-icons.zip)**，内含 100 个原始免费 PNG 及许可证。解压后打开 `pixel-ui-icons` 文件夹，使用 Python 3.10 或更高版本运行以下命令。无需安装 Python 依赖包、游戏账号或在线服务。

```sh
python scripts/pick.py --list
python scripts/pick.py --theme sail "tall ship" compass "sea chart" parrot spyglass "treasure chest" --godot --out harbor
```

第二条命令会创建动图中最先展示的快捷栏。支持一到八个格子，目标文件夹必须为新目录。省略 `--godot` 则仅导出 PNG、许可证和 JSON 索引。每张原始 PNG 均保留 16 × 16 或 32 × 32 分辨率。

对于 **RPG Maker MV 和 MZ**，请查看 `selection.json` 中的 `sheet_id`。harbor 快捷栏使用的是我们[免费图集](ICONSET.zh-Hans.md)上的 ID **23, 14, 17, 15, 22, 24**。若将其追加到其他图集，请使用新的 ID。

## 素材包里有鲸鱼吗？

```sh
python scripts/pick.py --theme sail --show-packs whale
```

鲸鱼是 [Age of Sail 素材包（原价 US$6）](https://dlate-1201.itch.io/age-of-sail-pixel-ui?utm_source=github&utm_medium=example&utm_campaign=pixel_hotbars) 中的 48 个图标之一。12 个免费航海图标中包含船和鹦鹉。该完整包也以文件 07 的形式收录在 [World Pixel UI Bundle](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=example&utm_campaign=pixel_hotbars) 的第 2 部分中，只需购买一次。

已经拥有该素材包？在本地提供你的原始 ZIP 文件，并在此命令中替换为你的文件路径。

```sh
python scripts/pick.py --theme sail compass whale parrot --owned "age-of-sail-pixel-ui-4-palettes.zip" --godot --out wharf
```

选择器通过校验和识别原始独立素材包、完整合集包及其两个分卷 ZIP。如有多个文件，请重复使用 `--owned`。较新或重新打包的压缩包可能无法识别。免费文件优先。对于额外选项，选择器每个素材包使用一套配色方案。公开下载不包含任何付费图标。

## 配合助手使用

[Agent Skill](skills/pixel-ui-icons/SKILL.md) 使用相同的离线选择器。在你的项目文件夹中，通过 [skills CLI](https://skills.sh/docs) 即可用一个 97 KB 的压缩包获取选择器、100 个图标及其许可证。

```sh
npx skills add https://agents.reseorch-ai.com --skill pixel-ui-icons
```

[检查压缩包摘要](https://agents.reseorch-ai.com/.well-known/agent-skills/index.json) · [对比四个物品栏](showcase/README.md)

如需从 GitHub 安装，请运行 `npx skills add DLAte-1201/free-pixel-ui-godot-rpgmaker --skill pixel-ui-icons`。两个来源提供的文件完全相同。

> Use $pixel-ui-icons to make a six-slot Godot hotbar with a tall ship, compass, sea chart, parrot, spyglass and treasure chest. Use free nautical art, keep this order and put the result in a new folder.

选择器不会向任何地方发送你的文件名或搜索内容。通过 CLI 安装需要联网。可选的商店链接包含活动标签。

ReSeorch.AI 出售完整版素材包。这些场景、工具和美术作品均在 AI 辅助下制作。The free art is under [CC BY 4.0](LICENSE.md). Use it, change it and share it, also commercially, with this credit: "Pixel UI by Gyeongmin Seo (Hardcoal Games), CC BY 4.0". 每个文件夹中的原始声明适用于对应美术作品。
