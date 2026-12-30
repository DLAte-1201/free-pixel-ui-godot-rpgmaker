# Godot · Amber CRT

▶ [**World Pixel UI Kit: Experimente a demo no seu navegador**](https://reseorch-ai.com/pixel-ui-kit/?utm_source=github&utm_medium=godot&utm_campaign=ui_kit) (Godot 4) · [Gumroad](https://reseorchai.gumroad.com/l/world-pixel-ui-kit?utm_source=github&utm_medium=godot&utm_campaign=ui_kit)

[<img src="showcase/seo-gyeongmin.png" width="64" height="64" alt="Seo Gyeongmin">](https://www.youtube.com/watch?v=vmly34p7kMA&t=42s) **Seo Gyeongmin (서경민)** · [ReSeorch.AI](https://reseorch-ai.com/en/) · Hardcoal Games

Os preços de inverno no itch.io terminam em 5 de janeiro de 2027, às 15:00 UTC. Pacotes individuais voltam para $6.

![Botões do Godot mudam ao passar o mouse e ao clicar. As checkboxes de Música e Legendas ligam e desligam.](previews/runtime/amber-controls.gif)

[**Download do ZIP gratuito**](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.1.0/amber-godot-project.zip) · [Fonte](samples/retro-pixel-ui-godot) · [Captura de tela](previews/runtime/amber.png)

Extraia, importe o `project.godot` no Godot 4.3+ e pressione **F5**. Tente marcar a opção **Subtitles** no menu de exemplo.

Criando um inventário? [Edite uma hotbar retrô no seu navegador](https://agents.reseorch-ai.com/pixel-hotbar#89,91,93,96,97,100) e exporte uma cena gratuita, ou [teste quatro hotbars prontas](HOTBAR.pt-BR.md).

## Pular controles desabilitados com Tab no Godot 4

Teste isso em uma cópia da [cena de demonstração Amber](samples/retro-pixel-ui-godot/addons/retro_pixel_ui_free/demo.tscn). Na amostra original, ambos os controles escurecidos ainda recebem foco do teclado. Você pode pulá-los sem alterar a arte.

1. Em `Margin/Root/Controls`, selecione `Buttons/Disabled` e `Checks/CheckDisabled`.
2. No Inspector, defina **Focus → Mode** como **None** em ambos. Não altere os outros controles. [Os modos de foco do Godot](https://docs.godotengine.org/en/stable/classes/class_control.html#enum-control-focusmode) determinam quais controles podem receber foco.
3. Execute a cena, foque no **Button** e pressione Tab quatro vezes. O esperado é: **Toggled → Music → Subtitles → Button**. Shift+Tab deve levar você de volta para **Subtitles**. Pressione Enter para alternar.

Testamos esta ordem de foco no Godot 4.7.2. O GIF acima mostra os controles originais do mouse. O projeto gratuito inclui tudo o que é necessário para este exercício.

Para mais três paletas de cores, veja o [Retro Pixel UI](https://dlate-1201.itch.io/retro-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=amber_keyboard_1220&utm_content=retro-pixel-ui). Para todos os oito pacotes e o bônus coreano, confira o [World Pixel UI Bundle](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=godot&utm_campaign=amber_keyboard_1220&utm_content=world-pixel-ui-bundle).

## Use no seu jogo

Copie `addons/retro_pixel_ui_free` para a pasta `addons` do seu projeto. Defina o **Theme** de um Control pai para `amber.tres` e o **Texture Filter** para **Nearest**. Button, CheckBox e Label herdam o tema. Use um fundo escuro.

O projeto gratuito inclui Galmuri11, 16 ícones e dois cursores. [O uso comercial em jogos é permitido](samples/retro-pixel-ui-godot/addons/retro_pixel_ui_free/LICENSE.txt). Mantenha a [licença da fonte](samples/retro-pixel-ui-godot/addons/retro_pixel_ui_free/fonts/OFL.txt) junto com a fonte. A arte gratuita está sob [CC BY 4.0](LICENSE.md). Use, altere e compartilhe, inclusive comercialmente, com este crédito: "Pixel UI by Gyeongmin Seo (Hardcoal Games), CC BY 4.0".

Capturamos os cliques programados no Godot 4.7.2. O download não requer scripts ou plugins. [Como usamos IA para criar o pack](samples/retro-pixel-ui-godot/addons/retro_pixel_ui_free/README.txt)

## 34 temas para Godot

[Retro Pixel UI · $3.00 na promoção de inverno](https://dlate-1201.itch.io/retro-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=retro-pixel-ui) adiciona Fantasy, Green Terminal e Ice LCD ao Amber. [Compare os quatro](#retro-pixel-ui).

[World Pixel UI Bundle · USD 9](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=bundle). Inclui todos os oito pacotes mais Hanji e Dancheong.

[Bundle no Gumroad](https://reseorchai.gumroad.com/l/world-pixel-ui-bundle?utm_source=github&utm_medium=demo&utm_campaign=amber_crt&utm_content=bundle) · [Veja os mascotes e o inventário em movimento](README.pt-BR.md#world-pixel-ui-bundle)

Os temas pagos abaixo utilizam o mesmo menu de 240 × 112 no Godot 4.7.2. Cada tema inclui seu próprio fundo de Panel. Controles escurecidos ficam desativados.

Para um tema pago, copie a pasta inteira de `godot/` para a raiz do seu projeto. Use um Panel atrás dos controles para manter o texto legível em paletas claras.

[Botões e cursores](PARTS.pt-BR.md) · [Comparar preços](README.md#compare-prices) · [Skins para RPG Maker](RPG-MAKER.pt-BR.md) · [Todas as amostras](README.pt-BR.md)

[Retro Pixel UI](#retro-pixel-ui) · [Korean Dancheong](#korean-dancheong) · [Age of Sail](#age-of-sail) · [India Festival](#india-festival) · [China Festival](#china-festival) · [Wafu Teahouse](#wafu-teahouse) · [Thai Night Market](#thai-night-market) · [Indonesia Pasar Malam](#indonesia-pasar-malam) · [Día de Muertos](#día-de-muertos)

## Retro Pixel UI

[Demo gratuita do Amber](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.1.0/amber-godot-project.zip) · [Pacote completo · $3.00 na promoção de inverno no itch.io](https://dlate-1201.itch.io/retro-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=retro-pixel-ui)

Instale em `res://retro_ui/`.

| **Amber CRT** · amber.tres | **Fantasy** · fantasy.tres |
|:--|:--|
| [![Amber CRT no Godot](previews/compare/godot/retro-amber.png)](previews/compare/godot/retro-amber.png) | [![Fantasy no Godot](previews/compare/godot/retro-fantasy.png)](previews/compare/godot/retro-fantasy.png) |

| **Green Terminal** · `green.tres` | **Ice LCD** · `ice.tres` |
|:--|:--|
| [![Green Terminal no Godot](previews/compare/godot/retro-green.png)](previews/compare/godot/retro-green.png) | [![Ice LCD no Godot](previews/compare/godot/retro-ice.png)](previews/compare/godot/retro-ice.png) |

## Korean Dancheong

Exclusivo do bundle · [World Pixel UI Bundle · USD 9](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=world-pixel-ui-bundle) · [Gumroad](https://reseorchai.gumroad.com/l/world-pixel-ui-bundle?utm_source=github&utm_medium=readme&utm_campaign=world_pixel_ui) · [Veja as mascotes e o inventário em movimento](README.pt-BR.md#world-pixel-ui-bundle)

Instale em `res://korea_bonus/`.

| **Dancheong** · `dancheong.tres` | **Hanji** · `hanji.tres` |
|:--|:--|
| [![Dancheong no Godot](previews/compare/godot/korea-dancheong.png)](previews/compare/godot/korea-dancheong.png) | [![Hanji no Godot](previews/compare/godot/korea-hanji.png)](previews/compare/godot/korea-hanji.png) |

## Era da Navegação

[Amostra gratuita em PNG](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/age-of-sail-pixel-ui-free-sample.zip) · [Pacote completo · $3.00 na promoção de inverno no itch.io](https://dlate-1201.itch.io/age-of-sail-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=age-of-sail-pixel-ui)

Instale em res://sail_ui/.

| **Brass** · `brass.tres` | **Chart** · `chart.tres` |
|:--|:--|
| [![Brass no Godot](previews/compare/godot/sail-brass.png)](previews/compare/godot/sail-brass.png) | [![Chart no Godot](previews/compare/godot/sail-chart.png)](previews/compare/godot/sail-chart.png) |

| **Storm** · `storm.tres` | **Tropic** · `tropic.tres` |
|:--|:--|
| [![Storm no Godot](previews/compare/godot/sail-storm.png)](previews/compare/godot/sail-storm.png) | [![Tropic no Godot](previews/compare/godot/sail-tropic.png)](previews/compare/godot/sail-tropic.png) |

## Festival da Índia

[Amostra PNG grátis](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/india-festival-pixel-ui-free-sample.zip) · [Pack completo · $3.00 na promoção de inverno no itch.io](https://dlate-1201.itch.io/india-festival-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=india-festival-pixel-ui)

Instale em `res://india_ui/`.

| **Ganesh Chaturthi** · `chaturthi.tres` | **Diwali** · `diwali.tres` |
|:--|:--|
| [![Ganesh Chaturthi no Godot](previews/compare/godot/india-chaturthi.png)](previews/compare/godot/india-chaturthi.png) | [![Diwali no Godot](previews/compare/godot/india-diwali.png)](previews/compare/godot/india-diwali.png) |

| **Holi** · `holi.tres` | **Templo** · `temple.tres` |
|:--|:--|
| [![Holi no Godot](previews/compare/godot/india-holi.png)](previews/compare/godot/india-holi.png) | [![Templo no Godot](previews/compare/godot/india-temple.png)](previews/compare/godot/india-temple.png) |

## Festival da China

[Amostra gratuita em PNG](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/china-festival-pixel-ui-free-sample.zip) · [Pack completo · $3.00 na promoção de inverno no itch.io](https://dlate-1201.itch.io/china-festival-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=china-festival-pixel-ui)

Instale em `res://china_ui/.`

| **Ink Wash** · `inkwash.tres` | **Jade** · `jade.tres` |
|:--|:--|
| [![Ink Wash no Godot](previews/compare/godot/china-inkwash.png)](previews/compare/godot/china-inkwash.png) | [![Jade no Godot](previews/compare/godot/china-jade.png)](previews/compare/godot/china-jade.png) |

| **Lacquer** · lacquer.tres | **Porcelain** · porcelain.tres |
|:--|:--|
| [![Lacquer no Godot](previews/compare/godot/china-lacquer.png)](previews/compare/godot/china-lacquer.png) | [![Porcelain no Godot](previews/compare/godot/china-porcelain.png)](previews/compare/godot/china-porcelain.png) |

## Wafu Teahouse

[Amostra gratuita em PNG](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/wafu-teahouse-ui-free-sample.zip) · [Pacote completo · $3.00 na promoção de inverno no itch.io](https://dlate-1201.itch.io/wafu-teahouse-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=wafu-teahouse-ui) · [¥500 no BOOTH](https://booth.pm/ja/items/9376337)

Instale em `res://wafu_ui/`.

| **Ai** · `ai.tres` | **Sakura** · `sakura.tres` |
|:--|:--|
| [![Ai no Godot](previews/compare/godot/wafu-ai.png)](previews/compare/godot/wafu-ai.png) | [![Sakura no Godot](previews/compare/godot/wafu-sakura.png)](previews/compare/godot/wafu-sakura.png) |

| **Shu** · `shu.tres` | **Sumi** · `sumi.tres` |
|:--|:--|
| [![Shu no Godot](previews/compare/godot/wafu-shu.png)](previews/compare/godot/wafu-shu.png) | [![Sumi no Godot](previews/compare/godot/wafu-sumi.png)](previews/compare/godot/wafu-sumi.png) |

## Mercado Noturno Tailandês

[Amostra gratuita em PNG](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/thai-night-market-ui-free-sample.zip) · [Pacote completo · $6 no Gumroad](https://reseorchai.gumroad.com/l/thai-night-market-ui?utm_source=github&utm_medium=godot&utm_campaign=thai_night_market&utm_content=thai-night-market-ui)

Instale em `res://thai_ui/`.

| **Floating Market** · `floating_market.tres` | **Jasmine Leaf** · `jasmine_leaf.tres` |
|:--|:--|
| [![Floating Market no Godot](previews/compare/godot/thai-floating_market.png)](previews/compare/godot/thai-floating_market.png) | [![Jasmine Leaf no Godot](previews/compare/godot/thai-jasmine_leaf.png)](previews/compare/godot/thai-jasmine_leaf.png) |

| **Night Market** · night_market.tres | **Songkran** · songkran.tres |
|:--|:--|
| [![Night Market no Godot](previews/compare/godot/thai-night_market.png)](previews/compare/godot/thai-night_market.png) | [![Songkran no Godot](previews/compare/godot/thai-songkran.png)](previews/compare/godot/thai-songkran.png) |

## Indonesia Pasar Malam

[<img src="previews/runtime/Pip-four-palettes.gif" width="315" alt="Sob fileiras de lanternas, uma tartaruga acena ao lado de um espetinho de satay. O cursor passa por um bolo e depois por um pacote verde. A loja muda de azul para azul-petróleo, verde e vermelho. Pip dá uma mordida, um coração aparece e Pip pula.">](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/previews/runtime/Pip-four-palettes.mp4)

**Pip pega um lanche** · [Veja as quatro paletas em 4 segundos](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/previews/runtime/Pip-four-palettes.mp4)

Montado no Godot com a arte e os temas do pack pago. Implemente sua própria lógica de loja.

[Amostra gratuita em PNG](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/indonesia-pasar-malam-ui-free-sample.zip) · [Pack completo · $3.00 na promoção de inverno no itch.io](https://dlate-1201.itch.io/indonesia-pasar-malam-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=indonesia-pasar-malam-ui)

Instale em `res://indo_ui/`.

| **Pantai** · `pantai.tres` | **Pasar Malam** · `pasar_malam.tres` |
|:--|:--|
| [![Pantai no Godot](previews/compare/godot/indonesia-pantai.png)](previews/compare/godot/indonesia-pantai.png) | [![Pasar Malam no Godot](previews/compare/godot/indonesia-pasar_malam.png)](previews/compare/godot/indonesia-pasar_malam.png) |

| **Rempah** · `rempah.tres` | **Sawah** · `sawah.tres` |
|:--|:--|
| [![Rempah no Godot](previews/compare/godot/indonesia-rempah.png)](previews/compare/godot/indonesia-rempah.png) | [![Sawah no Godot](previews/compare/godot/indonesia-sawah.png)](previews/compare/godot/indonesia-sawah.png) |

## Dia dos Mortos

[Amostra PNG gratuita](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/dia-de-muertos-pixel-ui-free-sample.zip) · [Pacote completo · $6 no Gumroad](https://reseorchai.gumroad.com/l/dia-de-muertos-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=dia_de_muertos&utm_content=dia-de-muertos-pixel-ui)

Instale em `res://muertos_ui/`.

| **Cempasúchil** · cempasuchil.tres | **Papel** · papel.tres |
|:--|:--|
| [![Cempasúchil no Godot](previews/compare/godot/muertos-cempasuchil.png)](previews/compare/godot/muertos-cempasuchil.png) | [![Papel no Godot](previews/compare/godot/muertos-papel.png)](previews/compare/godot/muertos-papel.png) |

| **Plata** · `plata.tres` | **Vela** · `vela.tres` |
|:--|:--|
| [![Plata no Godot](previews/compare/godot/muertos-plata.png)](previews/compare/godot/muertos-plata.png) | [![Vela no Godot](previews/compare/godot/muertos-vela.png)](previews/compare/godot/muertos-vela.png) |

[World Pixel UI Bundle · USD 9](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=world-pixel-ui-bundle) · [Gumroad](https://reseorchai.gumroad.com/l/world-pixel-ui-bundle?utm_source=github&utm_medium=readme&utm_campaign=world_pixel_ui) · [Veja os mascotes e o inventário em movimento](README.pt-BR.md#world-pixel-ui-bundle) · [Amostras gratuitas e licenças](README.md#files-and-licence) · [Índice de arquivos](compare.json)

As tabelas de comparação mostram as edições pagas. Cada pacote possui sua própria licença. India, China e Día de Muertos incluem termos adicionais de uso respeitoso. Os guias contêm apenas prévias.
