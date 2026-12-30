# Mantenha as lanternas redondas no RPG Maker MV

[<img src="../showcase/seo-gyeongmin.png" width="64" height="64" alt="Seo Gyeongmin">](https://www.youtube.com/watch?v=vmly34p7kMA&t=42s) **Seo Gyeongmin (서경민)** · [ReSeorch.AI](https://reseorch-ai.com/en/) · Hardcoal Games

Os preços de inverno no itch.io terminam em 5 de janeiro de 2027 às 15:00 UTC. Packs individuais retornarão para $6.

[![As mesmas três skins de janela em 15 larguras. O padrão MV estica cada ornamento na linha superior. O Window Fit os repete na linha inferior.](Window-widths-MV.gif)](https://reseorch-ai.com/window-fit/)

O padrão MV está no topo. O Window Fit está abaixo. Ambas as linhas usam o mesmo PNG, tamanho de janela e ícones. Observe as lanternas laranjas enquanto o menu abre.

[**Baixe o kit MV gratuito**](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/Window-Fit-MV.zip) · [Teste quatro skins no seu navegador](https://reseorch-ai.com/window-fit/) · [Assista ao MP4 de seis segundos](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/mv/Window-widths-MV.mp4)

[Press kit com vídeo, screenshots originais e legendas](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/tree/main/mv/press#window-fit-for-rpg-maker-mv)

## Por que a borda estica

Os dois cantos ocupam 24 pixels cada. Com 96 pixels de largura, a faixa central se encaixa perfeitamente. Com 336 pixels, essa mesma faixa de 48 pixels precisa preencher 288 pixels. O MV a estica seis vezes. O Window Fit repete os ornamentos inteiros e deixa as lacunas para o trilho.

Capturamos cada linha separadamente no runtime da comunidade MV 1.6.1. A demo alterna entre 15 larguras por skin. Ela adiciona ou remove pares de ícones conforme o espaço muda. O layout da demo e o redimensionamento são independentes do plugin.

**Thai Night em 96 pixels.** O plugin espelha a lanterna amarela à direita mesmo nesta largura. Isso é uma exceção à nota de 96 pixels na ajuda do plugin v1.1.0. Pasar Malam e Cempasúchil seguem o padrão do MV original em 96 × 96.

## Experimente as três skins gratuitas

Salve um PNG como `img/system/Window.png` em uma cópia de teste do seu projeto. Os PNGs funcionam no MV e MZ. O plugin roda apenas no MV.

| Window.png Grátis | Packs opcionais |
|---|---|
| [Pasar Malam](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/samples/indonesia-pasar-malam-ui/img/system/Window.png) | [Indonesia Pasar Malam · $3.00 winter](https://dlate-1201.itch.io/indonesia-pasar-malam-ui?utm_source=github&utm_medium=mv&utm_campaign=pixel_winter_1219&utm_content=widths) |
| [Cempasúchil](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/samples/dia-de-muertos-pixel-ui/img/system/Window.png) | [Día de Muertos · $6 no Gumroad](https://reseorchai.gumroad.com/l/dia-de-muertos-pixel-ui?utm_source=github&utm_medium=mv&utm_campaign=dia_de_muertos&utm_content=widths) |
| [Night Market](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/samples/thai-night-market-ui/img/system/Window.png) | [Thai Night Market · $6 no Gumroad](https://reseorchai.gumroad.com/l/thai-night-market-ui?utm_source=github&utm_medium=mv&utm_campaign=thai_night_market&utm_content=widths) |

Todos os três packs já estão inclusos no [World Pixel UI](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=mv&utm_campaign=pixel_winter_1219&utm_content=widths_bundle). Se você possui o bundle, use a Parte 2, arquivos 05, 06 e 08.

## Compare um inventário completo

| MV com a skin original | Mesma skin com Window Fit |
|---|---|
| [![Longas faixas ao longo da borda do inventário no stock MV](Lanterns-stock.png)](Lanterns-stock.png) | [![Uma fileira de lanternas de papel individuais sobre os mesmos itens](Lanterns-fit.png)](Lanterns-fit.png) |

Nosso inventário de 720 pixels esticou uma faixa de 48 pixels para 672 pixels. Isso fez com que cada lanterna ficasse quatorze vezes mais larga. O Window Fit repete os ornamentos inteiros através do espaço e mantém os cantos no lugar. Ambas as imagens utilizam exatamente o mesmo `Window.png`.

[Espelho ZIP](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/mv/Window-Fit-MV.zip) · [Assista ao clipe de 9.6s](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/mv/Seven-Windows-MV.mp4) · [Leia o plugin](HardcoalWindowFit.js)

## Teste no seu próprio inventário

1. Faça um backup do seu arquivo `img/system/Window.png`. Copie `Skins/pasar-malam/Window.png` para a pasta `img/system/` do seu projeto. Reinicie o playtest e abra o inventário.
2. Copie `js/plugins/HardcoalWindowFit.js` para a pasta `js/plugins/` do seu projeto. Adicione o **HardcoalWindowFit** no Plugin Manager, ative-o, salve e reinicie o playtest.
3. Abra o mesmo inventário. Desative o plugin para retornar ao visual padrão.

O download gratuito inclui sete skins, 100 ícones e o plugin opcional para MV. **Mantenha o seu IconSet.png atual** se você já tiver itens no seu jogo. [Como adicionar ícones sem alterar os IDs](../ICONSET.pt-BR.md).

## Sete skins em uma única cena

[![Um inventário e uma escolha sobre contratar um papagaio, exibidos com sete skins de janela](Seven-Windows-MV.gif)](Seven-Windows-MV.mp4)

O papagaio é o ícone 15 na folha incluída. Gravamos esta cena no runtime da comunidade RPG Maker MV 1.6.1. A demo utiliza a fonte Galmuri11 separadamente, um layout de inventário customizado, diálogos e um cursor via script. Esses elementos são apenas para a prévia.

| Skin | O que muda |
|---|---|
| Pasar Malam | O cordão da lanterna se repete em seu tamanho original. |
| [Thai Night](Night-stock.png) | [As lanternas mantêm seu formato.](Night-fit.png) |
| [Cempasúchil](Marigold-stock.png) | [Bandeiras inteiras alinham a borda superior.](Marigold-fit.png) |
| [Chart](Chart-stock.png) e Sumi | [Papel opaco com tinta escura e sem contorno de texto.](Chart-fit.png) |
| Jade e Green Terminal | O MV renderiza a arte original normalmente. |

**Fit Ornaments** e **Paper Look** podem ser desativados de forma independente. Ambos vêm ativados por padrão. Use as folhas originais. Editar os pixels opacos pode impedir o reconhecimento visual. Molduras com menos de 72 pixels em qualquer direção mantêm a renderização padrão do MV. Para menus estreitos, o Sawah omite o bandeirolas superior abaixo de 80 px. O Rempah e o Songkran mantêm a borda superior original abaixo de 76 px. O plugin é exclusivo para MV. [Baixe apenas as sete skins PNG para MV ou MZ](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/seven-window-skins.zip).

Execute o jogo em um playtest do MV ou através de um servidor web. Abrir um arquivo HTML local pode bloquear a leitura de pixels. O plugin compara pixels totalmente opacos, portanto, alterações apenas em pixels translúcidos ainda podem resultar em correspondência. Se outro plugin definir a opacidade de uma janela de papel para 255, a troca de skins pode restaurar para 192. Desative o Paper Look para permitir que esse plugin gerencie a opacidade.

## Já possui um pack?

Use o Window.png que você já possui. Faça um backup do seu plugin antigo e substitua js/plugins/HardcoalWindowFit.js pelo arquivo deste ZIP. Mantenha apenas uma entrada no Plugin Manager e reinicie o playtest. Seus ícones e paleta atuais serão mantidos.

A Versão 1.1 suporta estas nove bordas adicionais para MV. A arte já está inclusa nos pacotes. Nenhuma compra extra é necessária se você já possui o World Pixel UI bundle.

| Pack na Parte 2 | Outras paletas suportadas pelo Fit Ornaments |
|---|---|
| 05 · Thai Night Market | Floating Market, Jasmine Leaf, Songkran |
| 06 · Indonesia Pasar Malam | Pantai, Rempah, Sawah |
| 08 · Día de Muertos | Papel, Plata, Vela |

[Veja os inventários adaptados e compare os packs](https://reseorch-ai.com/window-fit/#palettes). O download gratuito ainda contém sete skins e 100 ícones.

## Mais paletas para o mesmo inventário

Pasar Malam é gratuito. [Veja as janelas Pantai, Rempah e Sawah](../RPG-MAKER.md#indonesia-pasar-malam) no [pacote Indonesia ($3.00 winter)](https://dlate-1201.itch.io/indonesia-pasar-malam-ui?utm_source=github&utm_medium=mv&utm_campaign=pixel_winter_1219&utm_content=indonesia-pasar-malam-ui). O World Pixel UI também inclui este pacote. O Window Fit 1.1 também se ajusta às bordas de todas essas três paletas.

Chart é gratuito. Brass, Storm e Tropic utilizam o renderizador padrão do MV. [Compare Brass, Storm e Tropic no mesmo inventário](../RPG-MAKER.md#age-of-sail). O [pacote Age of Sail no itch.io](https://dlate-1201.itch.io/age-of-sail-pixel-ui?utm_source=github&utm_medium=mv&utm_campaign=pixel_winter_1219&utm_content=age-of-sail-pixel-ui) inclui todos os quatro por $3.00 durante a promoção de inverno (geralmente $6). Se você possui o World Pixel UI, procure pelo arquivo 07 na Part 2. Você já o possui.

A arte gratuita está sob [CC BY 4.0](../LICENSE.md). Use, altere e compartilhe, inclusive comercialmente, com este crédito: "Pixel UI by Gyeongmin Seo (Hardcoal Games), CC BY 4.0". Cada pasta inclui sua respectiva licença. Consulte o [plugin header](HardcoalWindowFit.js) para os termos de uso do código.

[Conteúdo do kit e checksum](kit.json) · [Detalhes da captura](media.json)
