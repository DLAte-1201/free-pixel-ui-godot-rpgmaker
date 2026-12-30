# Hotbars em pixel art grátis para Godot 4

[English](HOTBAR.md) · [Deutsch](HOTBAR.de.md) · [Español](HOTBAR.es.md) · [Bahasa Indonesia](HOTBAR.id.md) · [日本語](HOTBAR.ja.md) · Português (Brasil) · [ไทย](HOTBAR.th.md) · [简体中文](HOTBAR.zh-Hans.md)

[![Seis slots de inventário no Godot. A seleção percorre suprimentos de navio, um mercado noturno tailandês, uma casa de chá japonesa e um menu retrô.](previews/runtime/godot-hotbars.gif)](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/pixel-hotbars-godot.zip)

**[Baixe as quatro cenas do Godot](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/pixel-hotbars-godot.zip)** · [Edite uma barra online](https://agents.reseorch-ai.com/pixel-hotbar) · [Seletor offline](#make-your-own-bar) · [Ver todos os 100](ICONS.pt-BR.md)

Descompacte o projeto, importe `project.godot` e pressione **F5**. Clique em um slot, navegue com as setas e pressione Space ou Enter. A borda dourada marca sua seleção. O seu jogo decide o que o item selecionado faz.

## Use uma no seu jogo

Copie uma pasta de `ui/panels/` para o seu projeto Godot. Abra o arquivo `Hotbar.tscn` ou adicione-o como filho de um Control. Cada barra de seis slots ocupa 464 × 86 pixels. Mantenha a pasta `icons` ao lado dela. Cada slot é um Button nativo. Conecte o sinal `pressed` à sua própria lógica de itens.

| Pasta | Seis ícones grátis | Pacote completo opcional |
|---|---|---|
| sail · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#23,14,17,15,22,24) | Veleiro, bússola, carta náutica, papagaio, luneta, baú do tesouro | [Age of Sail](https://dlate-1201.itch.io/age-of-sail-pixel-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |
| thai · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#48,42,40,43,37,47) | Tuk-tuk, arroz doce com manga, elefante, cesta, macarrão de barco, chá gelado | [Thai Night Market](https://reseorchai.gumroad.com/l/thai-night-market-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |
| wafu · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#8,2,5,6,12,3) | Lanterna de papel, bentô, carpa koi, gato da sorte, bule, dango | [Wafu Teahouse](https://dlate-1201.itch.io/wafu-teahouse-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |
| retro · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#89,91,93,96,97,100) | Bolsa, livro, chat, relógio, moeda, bandeira | [Retro Pixel UI](https://dlate-1201.itch.io/retro-pixel-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |

O projeto de exemplo roda sem plugins nem scripts. Gravamos as 24 seleções no Godot 4.7.2 e ajustamos o tempo do loop para esta página.

<a id="make-your-own-bar"></a>

## Crie sua própria barra

[Monte uma hotbar no navegador](https://agents.reseorch-ai.com/pixel-hotbar). Escolha um slot, toque em um ícone e exporte um ZIP. Copie a pasta PixelHotbar para o seu projeto Godot 4.3+. Ela inclui a cena, os PNGs escolhidos e suas licenças. O navegador cria o arquivo diretamente no seu dispositivo. Não é necessário fazer login nem enviar arquivos.

**[Baixe o seletor offline](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/pixel-ui-icons.zip)** com os 100 PNGs gratuitos originais e suas licenças. Descompacte, abra a pasta `pixel-ui-icons` e execute estes comandos com Python 3.10 ou superior. Não precisa de pacotes Python, conta de jogo nem serviço online.

```sh
python scripts/pick.py --list
python scripts/pick.py --theme sail "tall ship" compass "sea chart" parrot spyglass "treasure chest" --godot --out harbor
```

O segundo comando cria a barra exibida primeiro no clipe. Use de um a oito slots. O destino deve ser uma nova pasta. Omita `--godot` para exportar apenas os PNGs, licenças e um índice JSON. Cada PNG original mantém sua resolução de 16 × 16 ou 32 × 32.

Para **RPG Maker MV e MZ**, leia `sheet_id` em `selection.json`. A barra harbor usa os IDs **23, 14, 17, 15, 22, 24** na nossa [folha gratuita](ICONSET.pt-BR.md). Use os novos IDs se adicioná-la a outra folha.

## O pacote tem uma baleia?

```sh
python scripts/pick.py --theme sail --show-packs whale
```

A baleia é um dos 48 ícones do [pacote Age of Sail (preço regular US$6)](https://dlate-1201.itch.io/age-of-sail-pixel-ui?utm_source=github&utm_medium=example&utm_campaign=pixel_hotbars). Os 12 ícones marítimos gratuitos incluem o navio e o papagaio. O pacote completo também está na Parte 2 do [World Pixel UI Bundle](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=example&utm_campaign=pixel_hotbars) como arquivo 07. Compre apenas uma vez.

Já possui o pacote? Informe seu ZIP original localmente. Substitua o caminho dele neste comando.

```sh
python scripts/pick.py --theme sail compass whale parrot --owned "age-of-sail-pixel-ui-4-palettes.zip" --godot --out wharf
```

O seletor reconhece os pacotes individuais originais, o bundle completo e suas duas partes ZIP por checksum. Repita `--owned` para vários arquivos. Arquivos mais recentes ou reempacotados podem não ser reconhecidos. Arquivos gratuitos têm prioridade. Para as opções extras, o seletor usa uma paleta por pacote. O download público não contém ícones pagos.

## Use com um assistente

A [Agent Skill](skills/pixel-ui-icons/SKILL.md) usa o mesmo seletor offline. Na pasta do seu projeto, use o [skills CLI](https://skills.sh/docs) para baixar o seletor, os 100 ícones e suas licenças em um único arquivo de 97 KB.

```sh
npx skills add https://agents.reseorch-ai.com --skill pixel-ui-icons
```

[Verificar o resumo do arquivo](https://agents.reseorch-ai.com/.well-known/agent-skills/index.json) · [Comparar quatro inventários](showcase/README.md)

Para instalar pelo GitHub, use `npx skills add DLAte-1201/free-pixel-ui-godot-rpgmaker --skill pixel-ui-icons`. Ambas as fontes fornecem os mesmos arquivos.

> Use $pixel-ui-icons to make a six-slot Godot hotbar with a tall ship, compass, sea chart, parrot, spyglass and treasure chest. Use free nautical art, keep this order and put the result in a new folder.

O seletor não envia seus nomes de arquivo ou buscas para lugar nenhum. A instalação via CLI usa a rede. Links opcionais da loja incluem uma tag de campanha.

A ReSeorch.AI vende os pacotes completos. Criamos as cenas, ferramentas e artes com assistência de IA. A arte gratuita está sob [CC BY 4.0](LICENSE.md). Use, altere e compartilhe, inclusive comercialmente, com este crédito: "Pixel UI by Gyeongmin Seo (Hardcoal Games), CC BY 4.0". Os avisos originais em cada pasta cobrem a arte.
