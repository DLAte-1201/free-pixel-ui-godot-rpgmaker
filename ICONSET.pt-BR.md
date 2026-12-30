# 100 ícones grátis para RPG Maker MV e MZ

[English](ICONSET.md) · [Deutsch](ICONSET.de.md) · [Español](ICONSET.es.md) · [Bahasa Indonesia](ICONSET.id.md) · [日本語](ICONSET.ja.md) · Português (Brasil) · [ไทย](ICONSET.th.md) · [简体中文](ICONSET.zh-Hans.md)

[<img src="showcase/seo-gyeongmin.png" width="64" height="64" alt="Seo Gyeongmin">](https://www.youtube.com/watch?v=vmly34p7kMA&t=42s) **Seo Gyeongmin (서경민)** · [ReSeorch.AI](https://reseorch-ai.com/en/) · Hardcoal Games

**Precisa dos menus combinando?** [Compare as paletas gratuitas e pagas](README.md#world-pixel-ui-bundle) ou [veja pacotes completos individuais](ICONS.pt-BR.md).

[![Assista a quatro menus de inventário funcionando com ícones, bordas e mascotes diferentes](showcase/World-Pixel-UI.gif)](showcase/README.md)

[**Baixe todos os 100 ícones em um ZIP ↓**](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/100-free-rpg-maker-icons.zip) · [Sete skins de janela grátis](RPG-MAKER.pt-BR.md) · [Ver todas as amostras](README.pt-BR.md)

O ZIP contém `IconSet.png`, um índice CSV e as licenças de oito amostras gratuitas. O primeiro slot está vazio. Os IDs 1–100 contêm cada um um ícone diferente. A arte gratuita está sob [CC BY 4.0](LICENSE.md). Use, altere e compartilhe, inclusive comercialmente, com este crédito: "Pixel UI by Gyeongmin Seo (Hardcoal Games), CC BY 4.0".

## Encontre uma imagem

[Pesquise por nome ou ID da folha](https://agents.reseorch-ai.com/pixel-hotbar#23,14,17,15,22,24) no navegador. Experimente `23` para o veleiro. **Export Godot scene** inclui os PNGs selecionados e licenças. [Seletor offline](HOTBAR.pt-BR.md#make-your-own-bar)

[**Escolha um dos 100 PNGs pela imagem**](ICONS.pt-BR.md) e salve-o no tamanho original.

[**Veja todos os 100 ícones com seus números**](pixel-icon-guide.pdf) · [Baixe o PDF de uma página](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/pixel-icon-guide.pdf)

Abra o PDF em um leitor e selecione uma imagem para baixar seu PNG original. Os originais indianos e retrô têm 16 × 16. Os outros seis conjuntos têm 32 × 32. Cada linha leva à licença daquele conjunto.

Para resultados em JSON, busque por [food](https://agents.reseorch-ai.com/api/products?q=food%20icons&max_usd=0), [Mexican sugar skull](https://agents.reseorch-ai.com/api/products?q=Mexican%20sugar%20skull&max_usd=0) ou [icon 32](https://agents.reseorch-ai.com/api/products?q=icon%2032&max_usd=0). Cada resultado em `icon_matches` traz a URL do PNG original, tamanho do arquivo, checksum, licença e ID na folha independente.

## Use a folha

**Começando com um banco de dados vazio?** Faça backup de `img/system/IconSet.png`, coloque a nova folha lá e reinicie o teste de jogo. Você pode usar a folha pronta sem instalar nada.

**Já usa ícones?** Mantenha sua folha atual. Salve a [ferramenta Python](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/join_icons.py) ao lado do ZIP. Use Python 3.10 ou mais recente. Altere o primeiro caminho para apontar para o seu jogo.

```sh
python -m pip install "Pillow>=9.1"
python join_icons.py --base "My Game/img/system/IconSet.png" 100-free-rpg-maker-icons.zip --out merged
```

## Adicione ícones sem alterar IDs existentes

[Baixe a ferramenta Python](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/join_icons.py) · [Leia o código-fonte](join_icons.py)

Mantenha as imagens já atribuídas aos seus itens. A ferramenta lê seu `IconSet.png` atual, adiciona linhas abaixo dele e grava uma **nova pasta** com a folha combinada e um mapa de IDs. Ela roda localmente. Seu projeto fica intacto.

## Teste 12 ícones grátis

Salve [Wafu Teahouse](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/wafu-teahouse-ui-free-sample.zip) e `join_icons.py` na mesma pasta. Abra um terminal lá. Use Python 3.10 ou mais recente.

```sh
python -m pip install "Pillow>=9.1"
python join_icons.py --new wafu-teahouse-ui-free-sample.zip --out teahouse
```

Abra `teahouse/IconSet.png`. O slot 0 permanece vazio e os IDs 1–12 contêm os ícones. Use `--new` para um teste ou jogo vazio. Para um projeto existente, comece com `--base`.

## Mantenha os ícones do seu jogo

Altere o primeiro caminho para a folha do seu projeto. Adicione quantos pacotes individuais precisar, na ordem desejada.

```sh
python join_icons.py --base "My Game/img/system/IconSet.png" wafu-teahouse-ui-free-sample.zip age-of-sail-pixel-ui-free-sample.zip --out combined
```

Se a sua folha original tiver 20 linhas, os IDs 0–319 mantêm suas imagens. As duas amostras adicionam os IDs 320–343.

1. Verifique `combined/ids.csv` para o número de origem, nome do arquivo e novo ID. Para uma folha, o ID antigo é a posição naquela folha de entrada.
2. Faça backup da folha existente fora do seu projeto. Teste o novo `IconSet.png` em uma cópia da pasta `img/system` do jogo.
3. Reinicie o teste de jogo. Confira um item conhecido e depois atribua um dos novos IDs a um item de teste.

### Seis ZIPs grátis com 12 ícones cada

[Wafu Teahouse](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/wafu-teahouse-ui-free-sample.zip) · [Age of Sail](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/age-of-sail-pixel-ui-free-sample.zip) · [China Festival](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/china-festival-pixel-ui-free-sample.zip) · [Thai Night Market](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/thai-night-market-ui-free-sample.zip) · [Pasar Malam](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/indonesia-pasar-malam-ui-free-sample.zip) · [Día de Muertos](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/dia-de-muertos-pixel-ui-free-sample.zip)

### Usando folhas completas

O [Retro Pixel Icon Set · $2](https://reseorchai.gumroad.com/l/maker-iconset-48?utm_source=github&utm_medium=guide&utm_campaign=iconset) contém 48 designs em Fantasy e Amber. Use o ZIP dele para Fantasy ou passe o `IconSet_amber.png` extraído para Amber. Você também pode passar ambos juntos.

O mesmo conjunto está disponível no [BOOTH por ¥250](https://booth.pm/ja/items/9376250). Os IDs gratuitos 85–100 correspondem exatamente a 16 ícones Amber, em ordem diferente. Se precisar apenas desses 16, a folha gratuita já os inclui. Confira os IDs de slot antes de substituir uma folha existente.

```sh
python join_icons.py --base "My Game/img/system/IconSet.png" maker-iconset-48.zip --out retro
```

Uma folha completa mantém seu preenchimento. Em uma base de 20 linhas, o primeiro design cai em 321 porque a folha de entrada tem o slot 0 vazio. Use o mapa para ver onde cada ícone visível foi parar.

#### IDs de folha independente para os 16 ícones compartilhados

Free sheet ID é o slot na `IconSet.png` gratuita. Amber ID é o slot na `IconSet_amber.png` independente. Nenhum deles é o ID após `join_icons.py` adicionar linhas.

| Free sheet ID | Amber ID | Icon |
|---:|---:|:--|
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

## Formatos de arquivo e automação

- Folhas padrão de 512px de largura com 16 colunas de quadrados de 32px. A ferramenta limita a altura de saída a 8192px. Grades personalizadas exigem um layout diferente.
- Cada ZIP usa um `IconSet.png` ou, se ausente, os PNGs em `sprites/icons/`. Descompacte pacotes externos primeiro. Escolha um único PNG diretamente se um ZIP contiver várias folhas.
- Para ícones soltos, passe uma pasta de PNGs 32×32 ou 16×16. Os arquivos carregam em ordem alfabética. Ícones pequenos são ampliados com amostragem nearest-neighbor.
- Substitua `--out combined` por `--dry-run` para receber JSON em stdout sem criar arquivos. Uma execução normal salva o mesmo mapa em `ids.json`, incluindo hashes dos arquivos de base e saída. Os números de origem começam em 1. Células vazias não têm entrada no mapa.
- Cada execução requer uma pasta de destino nova. Para alterar a seleção, execute novamente a partir da base original. A ferramenta verifica entradas inteiras idênticas dentro de uma mesma execução. Ela não procura duplicatas dentro de uma mesclagem anterior.

Testamos o desenho de ícones do RPG Maker MV em relação aos pixels originais para 64 slots existentes e todos os 100 novos ícones. Um teste separado cobriu 386 adições de pacotes mistos. Para MZ, verifique se seu [IconSet.png](https://rpgmakerofficial.com/product/MZ_help-en/01_11_01.html) usa a grade acima. Nosso teste em tempo de execução cobriu apenas MV.

Mantenha a licença original de cada asset. Use a arte combinada no seu jogo conforme esses termos. Mantenha folhas mescladas com assets restritos fora de repositórios públicos.
