# RPG Maker MVでランタンを丸いまま保つ方法

[<img src="../showcase/seo-gyeongmin.png" width="64" height="64" alt="Seo Gyeongmin">](https://www.youtube.com/watch?v=vmly34p7kMA&t=42s) **Seo Gyeongmin (서경민)** · [ReSeorch.AI](https://reseorch-ai.com/en/) · Hardcoal Games

itch.ioでのウィンターセール価格は、2027年1月5日 15:00 UTCに終了します。その後、単品パックは$6に戻ります。

[![15種類の幅で表示される3種類のウィンドウスキン。Stock MVでは最上段の装飾が引き伸ばされますが、Window Fitでは最下段に装飾を維持したままリピート表示します。](Window-widths-MV.gif)](https://reseorch-ai.com/window-fit/)

Stock MVが上段、Window Fitが下段です。どちらも同じPNG、ウィンドウサイズ、アイコンを使用しています。メニューを開いた際のオレンジ色の提灯の動きに注目してください。

[**無料のMVキットを入手**](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.4.0/Window-Fit-MV.zip) · [ブラウザで4種類のスキンを試す](https://reseorch-ai.com/window-fit/) · [6秒間のMP4動画を見る](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/mv/Window-widths-MV.mp4)

[動画、オリジナルスクリーンショット、キャプション付きのプレスキット](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/tree/main/mv/press#window-fit-for-rpg-maker-mv)

## なぜボーダーが引き伸ばされるのか

両端のコーナーはそれぞれ24ピクセルを使用します。幅が96ピクセルの場合、中央のストリップはぴったり収まります。しかし幅が336ピクセルの場合、同じ48ピクセルのストリップで288ピクセルを埋めなければなりません。MVではこれが6倍に引き伸ばされてしまいます。Window Fitを使用すると、装飾が繰り返され、隙間がレイル（枠線）として残ります。

MV 1.6.1 community runtimeにおいて、各行を個別にキャプチャしました。デモでは、各スキンにつき15種類の幅を順に切り替えて表示します。スペースの変化に合わせて、アイコンのペアを追加または削除します。なお、デモのレイアウトおよびリサイズ機能は、本プラグインとは独立しています。

**Thai Night at 96 pixels.** このプラグインは、96ピクセルの幅においても右側の黄色いランタンをミラーリングして表示します。これはv1.1.0のプラグインヘルプにある96ピクセルに関する注記の例外事項です。Pasar MalamとCempasúchilは、96 × 96においてMVの標準仕様に準拠しています。

## 3種類の無料スキンを試す

プロジェクトのテスト用コピー内に、PNGファイルを `img/system/Window.png` として保存してください。PNGファイルはMVとMZの両方で使用可能です。なお、プラグインはMVのみで動作します。

| 無料版 Window.png | itch.io のオプションパック |
|---|---|
| [Pasar Malam](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/samples/indonesia-pasar-malam-ui/img/system/Window.png) | [Indonesia Pasar Malam · $3.00 winter](https://dlate-1201.itch.io/indonesia-pasar-malam-ui?utm_source=github&utm_medium=mv&utm_campaign=pixel_winter_1219&utm_content=widths) |
| [Cempasúchil](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/samples/dia-de-muertos-pixel-ui/img/system/Window.png) | [Día de Muertos · Gumroadで$6](https://reseorchai.gumroad.com/l/dia-de-muertos-pixel-ui?utm_source=github&utm_medium=mv&utm_campaign=dia_de_muertos&utm_content=widths) |
| [Night Market](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/samples/thai-night-market-ui/img/system/Window.png) | [Thai Night Market · Gumroadで$6](https://reseorchai.gumroad.com/l/thai-night-market-ui?utm_source=github&utm_medium=mv&utm_campaign=thai_night_market&utm_content=widths) |

これら3つのパックはすべて [World Pixel UI](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=mv&utm_campaign=pixel_winter_1219&utm_content=widths_bundle) に含まれています。バンドルをご購入済みの方は、Part 2 のファイル 05、06、08 を使用してください。

## インベントリ全アイテムの比較

| オリジナルスキン使用時のMV | Window Fit設定時のスキン |
|---|---|
| [![MVのインベントリ端に長い隙間ができている様子](Lanterns-stock.png)](Lanterns-stock.png) | [![同じアイテムの上に紙提灯が並んでいる様子](Lanterns-fit.png)](Lanterns-fit.png) |

720ピクセルのインベントリでは、48ピクセルの帯が672ピクセルまで引き伸ばされていました。その結果、提灯1つあたりの幅が14倍になってしまっています。Window Fit設定では、隙間に装飾を繰り返し表示させることで、角の位置を正しく保ちます。どちらの写真も、使用している `Window.png` は全く同じものです。

[ZIPミラー](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/mv/Window-Fit-MV.zip) · [9.6秒の動画を見る](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/mv/Seven-Windows-MV.mp4) · [プラグインの詳細を読む](HardcoalWindowFit.js)

## 自身のインベントリで試す

1. プロジェクト内の `img/system/Window.png` をバックアップしてください。`Skins/pasar-malam/Window.png` をプロジェクトの `img/system/` フォルダにコピーします。その後、テストプレイを再起動してインベントリを開いてください。
2. `js/plugins/HardcoalWindowFit.js` をプロジェクトの `js/plugins/` フォルダにコピーします。プラグインマネージャーで **HardcoalWindowFit** を追加してONにし、保存してからテストプレイを再起動してください。
3. 再度インベントリを開きます。プラグインをOFFにすると、標準の見た目に戻ります。

無料版には7種類のスキン、100個のアイコン、およびオプションのMVプラグインが含まれています。すでにゲーム内にアイテムが存在する場合は、**既存の IconSet.png を上書きしないよう注意してください**。[IDをずらさずにアイコンを追加する方法](../ICONSET.ja.md)

## 1つのシーンに7種類のスキンを搭載

[![7種類のウィンドウスキンを使用した、インベントリとオウムの雇用選択画面](Seven-Windows-MV.gif)](Seven-Windows-MV.mp4)

オウムのアイコンは、同梱のシートの15番です。このシーンは RPG Maker MV 1.6.1 のコミュニティランタイムで録画されました。デモ版では、プレビュー用に別途用意した Galmuri11 フォント、カスタムインベントリレイアウト、ダイアログ、およびスクリプトによるカーソルを使用しています。

| スキン | 変更点 |
|---|---|
| Pasar Malam | ランタンの列が元のサイズのまま繰り返されます。 |
| [Thai Night](Night-stock.png) | [ランタンの形状が維持されます。](Night-fit.png) |
| [Cempasúchil](Marigold-stock.png) | [上端に旗が隙間なく並びます。](Marigold-fit.png) |
| [Chart](Chart-stock.png) および Sumi | [濃いインクを使用した不透明な紙で、文字の縁取りはありません。](Chart-fit.png) |
| Jade および Green Terminal | MVは元のグラフィックを通常通り描画します。 |

**Fit Ornaments** と **Paper Look** は個別にオフにできます。両方ともデフォルトではオンになっています。元のシートを使用してください。不透明なピクセルを編集すると、デザインが判別できなくなる恐れがあります。縦横どちらかのサイズが 72 ピクセル未満のフレームでは、MV のデフォルトレンダリングが維持されます。幅の狭いメニューの場合、Sawah は 80 px 未満のとき上部のペナントを省略します。Rempah と Songkran は、76 px 未満のときは元の（stock）上端を維持します。このプラグインは MV 専用です。[MV または MZ 用の 7 つの PNG スキンのみをダウンロード](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.1.0/seven-window-skins.zip)。

MVのプレイテスト、またはWebサーバー経由でゲームを実行してください。ローカルのHTMLファイルを直接開くと、ピクセルの読み取りがブロックされる場合があります。このプラグインは完全に不透明なピクセルを比較するため、半透明のピクセルのみを変更した場合は、依然として一致とみなされる可能性があります。もし他のプラグインによってPaper Lookのウィンドウの不透明度が255に設定されている場合、スキンを切り替えると192に戻ることがあります。不透明度の管理を他のプラグインに任せたい場合は、Paper Lookをオフにしてください。

## すでにパックをお持ちですか？

お手持ちの Window.png を使用してください。古いプラグインをバックアップした後、js/plugins/HardcoalWindowFit.js をこの ZIP 内のファイルに置き換えてください。Plugin Manager には単一のエントリのみを残し、プレイテストを再起動してください。既存のアイコンやパレットはそのまま維持されます。

Version 1.1 では、新たに9種類の MV用ボーダーに対応しました。アート素材はパックに含まれています。World Pixel UI bundle をすでにお持ちの場合は、追加購入の必要はありません。

| Part 2 収録パック | Fit Ornaments が対応しているその他のパレット |
|---|---|
| 05 · Thai Night Market | Floating Market, Jasmine Leaf, Songkran |
| 06 · Indonesia Pasar Malam | Pantai, Rempah, Sawah |
| 08 · Día de Muertos | Papel, Plata, Vela |

[適合済みのインベントリを確認し、各パックを比較する](https://reseorch-ai.com/window-fit/#palettes)。無料版にも7種類のスキンと100個のアイコンが含まれています。

## 同じインベントリ用の追加パレット

Pasar Malamは無料です。[Indonesia pack ($3.00 winter)](https://dlate-1201.itch.io/indonesia-pasar-malam-ui?utm_source=github&utm_medium=mv&utm_campaign=pixel_winter_1219&utm_content=indonesia-pasar-malam-ui) に含まれる [Pantai、Rempah、Sawah のウィンドウデザイン](../RPG-MAKER.md#indonesia-pasar-malam) をご確認ください。World Pixel UI にもこのパックが含まれています。また、Window Fit 1.1 を使用すれば、これら3つのパレットすべての枠線にフィットします。

Chartは無料です。Brass、Storm、Tropicは標準のMVレンダラーを使用しています。[同じインベントリ上でBrass、Storm、Tropicを比較する](../RPG-MAKER.md#age-of-sail)。[itch.ioのAge of Sailパック](https://dlate-1201.itch.io/age-of-sail-pixel-ui?utm_source=github&utm_medium=mv&utm_campaign=pixel_winter_1219&utm_content=age-of-sail-pixel-ui)には、ウィンターセール期間中に4種類すべてが$3.00で含まれています（通常は$6）。World Pixel UIをお持ちの場合は、Part 2のfile 07を探してください。すでに含まれています。

The free art is under [CC BY 4.0](../LICENSE.md). Use it, change it and share it, also commercially, with this credit: "Pixel UI by Gyeongmin Seo (Hardcoal Games), CC BY 4.0". 各フォルダにライセンスが含まれています。コードに関する利用規約については、[plugin header](HardcoalWindowFit.js)をご確認ください。

[キット内容とチェックサム](kit.json) · [キャプチャ詳細](media.json)
