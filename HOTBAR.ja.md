# Godot 4向け無料ピクセルホットバー

[English](HOTBAR.md) · [Deutsch](HOTBAR.de.md) · [Español](HOTBAR.es.md) · [Bahasa Indonesia](HOTBAR.id.md) · 日本語 · [Português (Brasil)](HOTBAR.pt-BR.md) · [ไทย](HOTBAR.th.md) · [简体中文](HOTBAR.zh-Hans.md)

[![Godot上の6つのインベントリスロット。船の物資、タイのナイトマーケット、日本の茶屋、レトロメニューの順に選択が移動します。](previews/runtime/godot-hotbars.gif)](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.5.0/pixel-hotbars-godot.zip)

**[4つのGodotシーンをダウンロード](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.5.0/pixel-hotbars-godot.zip)** · [オンラインでバーを編集](https://agents.reseorch-ai.com/pixel-hotbar) · [オフラインピッカー](#make-your-own-bar) · [全100種類を一覧](ICONS.ja.md)

プロジェクトを解凍し、`project.godot`をインポートして**F5**を押します。スロットをクリックするか矢印キーで移動し、SpaceまたはEnterを押します。金色の枠が選択位置を示します。選択したアイテムの処理はゲーム側で定義できます。

## ゲームに組み込む

`ui/panels/`内のフォルダをGodotプロジェクトにコピーします。`Hotbar.tscn`を開くか、Controlの子ノードとして追加してください。6スロットの各バーは464 × 86ピクセルです。`icons`フォルダは同じ階層に置いたままにしてください。各スロットは標準のButtonです。`pressed`シグナルを独自のアイテムロジックに接続します。

| フォルダ | 無料アイコン6点 | オプションの完全版パック |
|---|---|---|
| sail · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#23,14,17,15,22,24) | 帆船、コンパス、海図、オウム、望遠鏡、宝箱 | [Age of Sail](https://dlate-1201.itch.io/age-of-sail-pixel-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |
| thai · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#48,42,40,43,37,47) | トゥクトゥク、カオニャオ・マムアン、象、かご、ボートヌードル、アイスティー | [Thai Night Market](https://reseorchai.gumroad.com/l/thai-night-market-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |
| wafu · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#8,2,5,6,12,3) | 提灯、弁当、鯉、招き猫、急須、団子 | [Wafu Teahouse](https://dlate-1201.itch.io/wafu-teahouse-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |
| retro · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#89,91,93,96,97,100) | バッグ、本、チャット、時計、コイン、旗 | [Retro Pixel UI](https://dlate-1201.itch.io/retro-pixel-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |

サンプルプロジェクトはプラグインやスクリプトなしで動作します。このページ用にGodot 4.7.2で24回の選択操作を録画し、ループ時間を調整しました。

<a id="make-your-own-bar"></a>

## 自分だけのバーを作る

[ブラウザでホットバーを作成](https://agents.reseorch-ai.com/pixel-hotbar)。スロットを選んでアイコンをタップし、ZIPとしてエクスポートします。PixelHotbarフォルダをGodot 4.3+のプロジェクトにコピーしてください。シーン、選んだPNG、ライセンスが同梱されています。ファイルはお使いの端末上で生成されるため、サインインやアップロードは不要です。

**[オフラインピッカーを入手](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.5.0/pixel-ui-icons.zip)**すると、100個のオリジナル無料PNGとライセンスが付属します。解凍して`pixel-ui-icons`フォルダを開き、Python 3.10以降で以下のコマンドを実行します。追加のPythonパッケージ、ゲームアカウント、オンラインサービスは不要です。

```sh
python scripts/pick.py --list
python scripts/pick.py --theme sail "tall ship" compass "sea chart" parrot spyglass "treasure chest" --godot --out harbor
```

2つ目のコマンドは、動画の最初に表示されるバーを作成します。スロット数は1〜8個から選べます。出力先は新しいフォルダを指定してください。`--godot`を省略すると、PNG、ライセンス、JSONインデックスのみがエクスポートされます。各オリジナルPNGは16 × 16または32 × 32の解像度を維持します。

**RPG Maker MV / MZ**では、`selection.json`内の`sheet_id`を参照してください。harborバーは[無料シート](ICONSET.ja.md)上のID **23, 14, 17, 15, 22, 24**を使用します。別のシートに追記する場合は新しいIDを使用してください。

## パックにクジラは含まれますか？

```sh
python scripts/pick.py --theme sail --show-packs whale
```

クジラは[Age of Sailパック（通常価格US$6）](https://dlate-1201.itch.io/age-of-sail-pixel-ui?utm_source=github&utm_medium=example&utm_campaign=pixel_hotbars)に含まれる48アイコンの1つです。無料の海洋アイコン12点には船とオウムが含まれます。完全版パックは[World Pixel UI Bundle](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=example&utm_campaign=pixel_hotbars)のパート2にもファイル07として収録されています。重複購入にご注意ください。

すでにパックをお持ちですか？元のZIPファイルをローカルで指定してください。このコマンド内のパスを書き換えて実行します。

```sh
python scripts/pick.py --theme sail compass whale parrot --owned "age-of-sail-pixel-ui-4-palettes.zip" --godot --out wharf
```

ピッカーは元の個別パック、完全版バンドル、および2つの分割ZIPをチェックサムで認識します。複数のファイルがある場合は`--owned`を繰り返して指定してください。新しいアーカイブや再圧縮されたファイルは認識されない場合があります。無料ファイルが優先されます。追加アイコンにはパックごとに1パレットが使用されます。公開ダウンロードには有料アイコンは含まれていません。

## アシスタントと一緒に使う

[Agent Skill](skills/pixel-ui-icons/SKILL.md)も同じオフラインピッカーを使用します。プロジェクトフォルダから[skills CLI](https://skills.sh/docs)を実行すると、ピッカー、100個のアイコン、ライセンスが97 KBの1つのアーカイブで取得できます。

```sh
npx skills add https://agents.reseorch-ai.com --skill pixel-ui-icons
```

[アーカイブのダイジェストを確認](https://agents.reseorch-ai.com/.well-known/agent-skills/index.json) · [4つのインベントリを比較](showcase/README.md)

GitHubからインストールする場合は、`npx skills add DLAte-1201/free-pixel-ui-godot-rpgmaker --skill pixel-ui-icons`を使用します。どちらの取得元も同じファイルを提供します。

> Use $pixel-ui-icons to make a six-slot Godot hotbar with a tall ship, compass, sea chart, parrot, spyglass and treasure chest. Use free nautical art, keep this order and put the result in a new folder.

ピッカーはファイル名や検索語を外部に送信しません。CLIによるインストールではネットワークを使用します。オプションのストアリンクにはキャンペーンタグが含まれます。

ReSeorch.AIは完全版パックを販売しています。シーン、ツール、アートワークはAIの支援を受けて制作しました。The free art is under [CC BY 4.0](LICENSE.md). Use it, change it and share it, also commercially, with this credit: "Pixel UI by Gyeongmin Seo (Hardcoal Games), CC BY 4.0". 各フォルダ内の元の通知がアートワークに適用されます。
