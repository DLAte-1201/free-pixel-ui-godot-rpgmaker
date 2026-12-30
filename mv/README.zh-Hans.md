# 在 RPG Maker MV 中保持灯笼形状为圆形

[<img src="../showcase/seo-gyeongmin.png" width="64" height="64" alt="Seo Gyeongmin">](https://www.youtube.com/watch?v=vmly34p7kMA&t=42s) **Seo Gyeongmin (서경민)** · [ReSeorch.AI](https://reseorch-ai.com/en/) · Hardcoal Games

itch.io 上的冬季优惠价格将持续至 2027 年 1 月 5 日 15:00 UTC。优惠结束后，单包价格将恢复至 $6。

[![三种窗口皮肤在 15 种宽度下的效果。Stock MV 会拉伸顶行的装饰物。Window Fit 则在底行重复显示它们。](Window-widths-MV.gif)](https://reseorch-ai.com/window-fit/)

Stock MV 在上方。Window Fit 在下方。两行均使用相同的 PNG、窗口尺寸和图标。请观察菜单打开时橙色灯笼的变化。

[**免费获取 MV 版本资源包**](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.4.0/Window-Fit-MV.zip) · [在浏览器中试用四种皮肤](https://reseorch-ai.com/window-fit/) · [观看 6 秒演示视频](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/mv/Window-widths-MV.mp4)

[包含视频、原图截图及说明的媒体资料包](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/tree/main/mv/press#window-fit-for-rpg-maker-mv)

## 为什么边框会拉伸

两个角各占用 24 像素。在宽度为 96 像素时，中间的条纹部分正好填满。但在 336 像素宽度下，同样的 48 像素条纹必须填满 288 像素的空间。MV 会将其拉伸 6 倍。Window Fit 则会重复整个装饰图案，并将剩余间隙留给轨道。

我们在 MV 1.6.1 社区运行时分别捕获了每一行。Demo 会循环展示每种皮肤下的 15 种宽度。随着空间的改变，它会增加或减少图标对。Demo 的布局和缩放逻辑与插件本身是分离的。

**在 96 像素宽度下的 Thai Night。** 即使在此宽度下，该插件也会镜像显示右侧的黄色灯笼。这是对 v1.1.0 插件帮助文档中关于 96 像素说明的一个例外。Pasar Malam 和 Cempasúchil 在 96 × 96 宽度下与 MV 原生资源保持一致。

## 试用三款免费皮肤

在项目的测试副本中，将 PNG 文件保存为 `img/system/Window.png`。这些 PNG 文件同时适用于 MV 和 MZ。该插件仅在 MV 中运行。

| 免费版 Window.png | itch.io 上的可选扩展包 |
|---|---|
| [Pasar Malam](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/samples/indonesia-pasar-malam-ui/img/system/Window.png) | [Indonesia Pasar Malam · 冬季特惠 $3.00](https://dlate-1201.itch.io/indonesia-pasar-malam-ui?utm_source=github&utm_medium=mv&utm_campaign=pixel_winter_1219&utm_content=widths) |
| [Cempasúchil](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/samples/dia-de-muertos-pixel-ui/img/system/Window.png) | [Día de Muertos · Gumroad 售价 $6](https://reseorchai.gumroad.com/l/dia-de-muertos-pixel-ui?utm_source=github&utm_medium=mv&utm_campaign=dia_de_muertos&utm_content=widths) |
| [Night Market](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/samples/thai-night-market-ui/img/system/Window.png) | [Thai Night Market · Gumroad 售价 $6](https://reseorchai.gumroad.com/l/thai-night-market-ui?utm_source=github&utm_medium=mv&utm_campaign=thai_night_market&utm_content=widths) |

这三个资源包都已包含在 [World Pixel UI](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=mv&utm_campaign=pixel_winter_1219&utm_content=widths_bundle) 捆绑包中。如果您已购买该捆绑包，请使用 Part 2 中的文件 05、06 和 08。

## 对比完整背包

| 使用原版皮肤的 MV | 使用 Window Fit 模式的同款皮肤 |
|---|---|
| [![库存 MV 中背包边缘出现的长条纹纹理](Lanterns-stock.png)](Lanterns-stock.png) | [![在相同物品上方排列的单个纸灯笼](Lanterns-fit.png)](Lanterns-fit.png) |

我们的 720 像素库存界面将原本 48 像素的条纹拉伸到了 672 像素。这导致每个灯笼的宽度变成了原来的 14 倍。而 Window Fit 模式会在间隙处重复整个装饰物，并保持角落位置正确。两张图片使用的都是完全相同的 `Window.png`。

[ZIP 镜像](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/mv/Window-Fit-MV.zip) · [观看 9.6 秒演示视频](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/mv/Seven-Windows-MV.mp4) · [阅读插件文档](HardcoalWindowFit.js)

## 在你自己的背包中进行测试

1. 备份你项目的 `img/system/Window.png`。将 `Skins/pasar-malam/Window.png` 复制到项目的 `img/system/` 文件夹中。重启测试并打开背包界面。
2. 将 `js/plugins/HardcoalWindowFit.js` 复制到你项目的 `js/plugins/` 文件夹中。在插件管理器中添加 **HardcoalWindowFit**，将其启用，保存并重启测试。
3. 再次打开背包界面。禁用该插件即可恢复默认外观。

免费版包含 7 款皮肤、100 个图标以及可选的 MV 插件。如果你的游戏中已经有了物品，请**保留现有的 IconSet.png**。[如何在不改变 ID 的情况下添加图标](../ICONSET.zh-Hans.md)。

## 一个场景内包含 7 款皮肤

[![包含七款窗口皮肤的物品栏及雇佣鹦鹉的选择界面](Seven-Windows-MV.gif)](Seven-Windows-MV.mp4)

鹦鹉是包含的图集中第 15 号图标。我们是在 RPG Maker MV 1.6.1 社区运行时录制的此场景。Demo 使用了独立的 Galmuri11 字体、自定义物品栏布局、对话框以及脚本控制的光标。这些元素仅用于预览展示。

| Skin | 变更内容 |
|---|---|
| Pasar Malam | 灯笼串按原始尺寸重复排列。 |
| [Thai Night](Night-stock.png) | [灯笼保持其形状。](Night-fit.png) |
| [Cempasúchil](Marigold-stock.png) | [整排旗帜沿顶边排列。](Marigold-fit.png) |
| [Chart](Chart-stock.png) and Sumi | [使用深色墨水的半透明纸张，且无文字轮廓。](Chart-fit.png) |
| Jade and Green Terminal | MV 会像往常一样绘制原始美术资源。 |

**Fit Ornaments**（装饰适配）与 **Paper Look**（纸张质感）可以独立关闭。两者默认均处于开启状态。请使用原始图层。修改其不透明像素可能会导致识别异常。若框架在任一方向上的尺寸小于 72 像素，则保留 MV 的默认渲染效果。对于窄菜单，若顶端旗帜高度低于 80 px，Sawah 会将其省略。Rempah 和 Songkran 则会在顶端边缘低于 76 px 时保留原始样式。本插件仅适用于 MV。[仅下载适用于 MV 或 MZ 的七款 PNG 皮肤](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.1.0/seven-window-skins.zip)。

请在 MV Playtest 或 Web 服务器环境下运行游戏。直接打开本地 HTML 文件可能会导致像素读取受阻。本插件通过比对完全不透明的像素来进行识别，因此仅修改半透明像素仍能匹配成功。如果其他插件将纸张窗口（paper window）的不透明度设为 255，切换皮肤时可能会将其恢复为 192。若需让其他插件完全控制不透明度，请关闭 Paper Look。

## 您是否已拥有该资源包？

请使用您已有的 Window.png。请备份旧插件，并将此 ZIP 中的文件替换到 js/plugins/HardcoalWindow.js。在插件管理器中仅保留一个条目，然后重启测试运行。您现有的图标和调色板将保持不变。

Version 1.1 支持这新增的九种 MV 边框。美术资源已包含在资源包中。如果您已购买 World Pixel UI bundle，则无需额外购买。

| 第二部分包含的资源包 | Fit Ornaments 支持的其他配色方案 |
|---|---|
| 05 · Thai Night Market | Floating Market, Jasmine Leaf, Songkran |
| 06 · Indonesia Pasar Malam | Pantai, Rempah, Sawah |
| 08 · Día de Muertos | Papel, Plata, Vela |

[查看适配后的库存界面并对比资源包](https://reseorch-ai.com/window-fit/#palettes)。免费版仍包含 7 款皮肤和 100 个图标。

## 为同一库存界面提供更多配色方案

Pasar Malam 是免费的。[查看 [Indonesia pack ($3.00 winter)](https://dlate-1201.itch.io/indonesia-pasar-malam-ui?utm_source=github&utm_medium=mv&utm_campaign=pixel_winter_1219&utm_content=indonesia-pasar-malam-ui) 中的 Pantai、Rempah 和 Sawah 窗口](../RPG-MAKER.md#indonesia-pasar-malam)。World Pixel UI 也包含了此资源包。Window Fit 1.1 同样适配这三种配色方案的所有边框。

Chart 是免费的。Brass、Storm 和 Tropic 使用标准的 MV 渲染器。[在同一个背包界面中对比 Brass、Storm 和 Tropic](../RPG-MAKER.md#age-of-sail)。[itch.io 上的 Age of Sail 资源包](https://dlate-1201.itch.io/age-of-sail-pixel-ui?utm_source=github&utm_medium=mv&utm_campaign=pixel_winter_1219&utm_content=age-of-sail-pixel-ui)在冬季促销期间包含全部四款配色，价格为 $3.00（原价 $6）。如果您拥有 World Pixel UI，请在 Part 2 中查找文件 07。您已经拥有该资源。

The free art is under [CC BY 4.0](../LICENSE.md). Use it, change it and share it, also commercially, with this credit: "Pixel UI by Gyeongmin Seo (Hardcoal Games), CC BY 4.0". 每个文件夹中都包含其授权许可。有关代码条款，请参阅 [plugin header](HardcoalWindowFit.js)。

[资源包内容与校验码](kit.json) · [素材详情](media.json)
