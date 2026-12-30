# Barras de acceso rápido en pixel art gratis para Godot 4

[English](HOTBAR.md) · [Deutsch](HOTBAR.de.md) · Español · [Bahasa Indonesia](HOTBAR.id.md) · [日本語](HOTBAR.ja.md) · [Português (Brasil)](HOTBAR.pt-BR.md) · [ไทย](HOTBAR.th.md) · [简体中文](HOTBAR.zh-Hans.md)

[![Seis ranuras de inventario en Godot. La selección recorre provisiones de un barco, un mercado nocturno tailandés, una casa de té japonesa y un menú retro.](previews/runtime/godot-hotbars.gif)](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.5.0/pixel-hotbars-godot.zip)

**[Descarga las cuatro escenas de Godot](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.5.0/pixel-hotbars-godot.zip)** · [Edita una barra en línea](https://agents.reseorch-ai.com/pixel-hotbar) · [Selector sin conexión](#make-your-own-bar) · [Explora los 100 iconos](ICONS.es.md)

Descomprime el proyecto, importa `project.godot` y pulsa **F5**. Haz clic en una ranura, muévete con las teclas de flecha y pulsa Space o Enter. El borde dorado marca tu selección. Tu juego decide qué hace el objeto seleccionado.

## Usa una en tu juego

Copia una carpeta de `ui/panels/` en tu proyecto de Godot. Abre su archivo `Hotbar.tscn` o añádelo como nodo hijo de un Control. Cada barra de seis ranuras ocupa 464 × 86 píxeles. Mantén su carpeta `icons` a su lado. Cada ranura es un Button nativo. Conecta su señal `pressed` a tu propia lógica de objetos.

| Carpeta | Seis iconos gratis | Paquete completo opcional |
|---|---|---|
| sail · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#23,14,17,15,22,24) | Velero, brújula, carta náutica, loro, catalejo, cofre del tesoro | [Age of Sail](https://dlate-1201.itch.io/age-of-sail-pixel-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |
| thai · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#48,42,40,43,37,47) | Tuk-tuk, arroz pegajoso con mango, elefante, cesta, fideos de barco, té helado | [Thai Night Market](https://reseorchai.gumroad.com/l/thai-night-market-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |
| wafu · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#8,2,5,6,12,3) | Farol de papel, bento, koi, gato de la suerte, tetera, dango | [Wafu Teahouse](https://dlate-1201.itch.io/wafu-teahouse-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |
| retro · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#89,91,93,96,97,100) | Bolsa, libro, chat, reloj, moneda, bandera | [Retro Pixel UI](https://dlate-1201.itch.io/retro-pixel-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |

El proyecto de ejemplo funciona sin plugins ni scripts. Grabamos las 24 selecciones en Godot 4.7.2 y ajustamos la duración del bucle para esta página.

<a id="make-your-own-bar"></a>

## Crea tu propia barra

[Crea una barra de acceso rápido en tu navegador](https://agents.reseorch-ai.com/pixel-hotbar). Elige una ranura, toca un icono y exporta un ZIP. Copia la carpeta PixelHotbar en tu proyecto de Godot 4.3+. Incluye la escena, los PNG que elegiste y sus licencias. El navegador genera el archivo en tu dispositivo. No requiere inicio de sesión ni subida de archivos.

**[Obtén el selector sin conexión](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.5.0/pixel-ui-icons.zip)** con los 100 PNG gratuitos originales y sus licencias. Descomprímelo, abre la carpeta `pixel-ui-icons` y ejecuta estos comandos con Python 3.10 o superior. No se necesitan paquetes de Python, cuenta de juego ni servicio en línea.

```sh
python scripts/pick.py --list
python scripts/pick.py --theme sail "tall ship" compass "sea chart" parrot spyglass "treasure chest" --godot --out harbor
```

El segundo comando crea la barra que aparece primero en el clip. Usa de una a ocho ranuras. La carpeta de destino debe ser nueva. Omite `--godot` para exportar solo los PNG, las licencias y un índice JSON. Cada PNG original conserva su resolución de 16 × 16 o 32 × 32.

Para **RPG Maker MV y MZ**, consulta `sheet_id` en `selection.json`. La barra harbor usa los IDs **23, 14, 17, 15, 22, 24** en nuestra [hoja gratuita](ICONSET.es.md). Usa los nuevos IDs si la añades a otra hoja.

## ¿El paquete incluye una ballena?

```sh
python scripts/pick.py --theme sail --show-packs whale
```

La ballena es uno de los 48 iconos del [paquete Age of Sail (precio regular US$6)](https://dlate-1201.itch.io/age-of-sail-pixel-ui?utm_source=github&utm_medium=example&utm_campaign=pixel_hotbars). Los 12 iconos marítimos gratuitos incluyen el barco y el loro. El paquete completo también está en la Parte 2 de [World Pixel UI Bundle](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=example&utm_campaign=pixel_hotbars) como archivo 07. Cómpralo solo una vez.

¿Ya tienes el paquete? Proporciona tu ZIP original localmente. Sustituye su ruta en este comando.

```sh
python scripts/pick.py --theme sail compass whale parrot --owned "age-of-sail-pixel-ui-4-palettes.zip" --godot --out wharf
```

El selector reconoce los paquetes individuales originales, el lote completo y sus dos partes ZIP por suma de verificación. Repite `--owned` para varios archivos. Los archivos más recientes o reempaquetados pueden no ser reconocidos. Los archivos gratuitos tienen prioridad. Para las opciones adicionales, el selector usa una paleta por paquete. La descarga pública no contiene iconos de pago.

## Úsalo con un asistente

La [Agent Skill](skills/pixel-ui-icons/SKILL.md) utiliza el mismo selector sin conexión. Desde la carpeta de tu proyecto, usa [skills CLI](https://skills.sh/docs) para descargar el selector, los 100 iconos y sus licencias en un único archivo de 97 KB.

```sh
npx skills add https://agents.reseorch-ai.com --skill pixel-ui-icons
```

[Comprobar el resumen del archivo](https://agents.reseorch-ai.com/.well-known/agent-skills/index.json) · [Comparar cuatro inventarios](showcase/README.md)

Para instalar desde GitHub, usa `npx skills add DLAte-1201/free-pixel-ui-godot-rpgmaker --skill pixel-ui-icons`. Ambas fuentes ofrecen los mismos archivos.

> Use $pixel-ui-icons to make a six-slot Godot hotbar with a tall ship, compass, sea chart, parrot, spyglass and treasure chest. Use free nautical art, keep this order and put the result in a new folder.

El selector no envía tus nombres de archivo ni tus búsquedas a ningún lugar. La instalación mediante CLI usa la red. Los enlaces opcionales de la tienda incluyen una etiqueta de campaña.

ReSeorch.AI vende los paquetes completos. Creamos las escenas, las herramientas y el arte con asistencia de IA. El arte gratuito está bajo [CC BY 4.0](LICENSE.md). Úselo, modifíquelo y compártalo, también comercialmente, con este crédito: "Pixel UI by Gyeongmin Seo (Hardcoal Games), CC BY 4.0". Los avisos originales de cada carpeta cubren las obras de arte.
