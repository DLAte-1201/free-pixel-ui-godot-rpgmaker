# Mantén los faroles redondos en RPG Maker MV

[<img src="../showcase/seo-gyeongmin.png" width="64" height="64" alt="Seo Gyeongmin">](https://www.youtube.com/watch?v=vmly34p7kMA&t=42s) **Seo Gyeongmin (서경민)** · [ReSeorch.AI](https://reseorch-ai.com/en/) · Hardcoal Games

Los precios de invierno en itch.io terminan el 5 de enero de 2027 a las 15:00 UTC. Los packs individuales volverán a $6.

[![Las mismas tres skins de ventana en 15 anchos. El estiramiento estándar de MV deforma cada adorno de la fila superior. Window Fit los repite en la fila inferior.](Window-widths-MV.gif)](https://reseorch-ai.com/window-fit/)

El estilo estándar de MV está arriba. Window Fit está debajo. Ambas filas usan el mismo PNG, tamaño de ventana e iconos. Observa los farolillos naranjas cuando se abre el menú.

[**Descarga el kit MV gratis**](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.4.0/Window-Fit-MV.zip) · [Prueba cuatro skins en tu navegador](https://reseorch-ai.com/window-fit/) · [Mira el MP4 de seis segundos](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/mv/Window-widths-MV.mp4)

[Press kit con vídeo, capturas originales y descripciones](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/tree/main/mv/press#window-fit-for-rpg-maker-mv)

## Por qué se estira el borde

Las dos esquinas ocupan 24 píxeles cada una. Con un ancho de 96 píxeles, la franja central encaja perfectamente. A 336 píxeles, esa misma franja de 48 píxeles debe cubrir 288 píxeles. MV la estira seis veces su tamaño. Window Fit repite los adornos completos y deja los huecos en el riel.

Capturamos cada fila por separado en el community runtime de MV 1.6.1. La demo alterna entre 15 anchuras por cada skin. Añade o elimina pares de iconos a medida que cambia el espacio. El diseño de la demo y el redimensionado son independientes del plugin.

**Thai Night a 96 píxeles.** El plugin refleja el farol amarillo de la derecha incluso a este ancho. Esto es una excepción a la nota de los 96 píxeles en la ayuda del plugin v1.1.0. Pasar Malam y Cempasúchil coinciden con el stock de MV a 96 × 96.

## Prueba las tres skins gratuitas

Guarda un PNG como `img/system/Window.png` en una copia de prueba de tu proyecto. Los PNG funcionan en MV y MZ. El plugin funciona solo en MV.

| Window.png gratis | Pack opcional |
|---|---|
| [Pasar Malam](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/samples/indonesia-pasar-malam-ui/img/system/Window.png) | [Indonesia Pasar Malam · $3.00 winter](https://dlate-1201.itch.io/indonesia-pasar-malam-ui?utm_source=github&utm_medium=mv&utm_campaign=pixel_winter_1219&utm_content=widths) |
| [Cempasúchil](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/samples/dia-de-muertos-pixel-ui/img/system/Window.png) | [Día de Muertos · $6 en Gumroad](https://reseorchai.gumroad.com/l/dia-de-muertos-pixel-ui?utm_source=github&utm_medium=mv&utm_campaign=dia_de_muertos&utm_content=widths) |
| [Night Market](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/samples/thai-night-market-ui/img/system/Window.png) | [Thai Night Market · $6 en Gumroad](https://reseorchai.gumroad.com/l/thai-night-market-ui?utm_source=github&utm_medium=mv&utm_campaign=thai_night_market&utm_content=widths) |

Los tres packs ya están incluidos en [World Pixel UI](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=mv&utm_campaign=pixel_winter_1219&utm_content=widths_bundle). Si ya tienes el bundle, utiliza la Parte 2, archivos 05, 06 y 08.

## Compara un inventario completo

| MV con el skin original | Mismo skin con Window Fit |
|---|---|
| [![Largas estelas a lo largo del borde del inventario en stock MV](Lanterns-stock.png)](Lanterns-stock.png) | [![Una fila de linternas de papel individuales sobre los mismos objetos](Lanterns-fit.png)](Lanterns-fit.png) |

Nuestro inventario de 720 píxeles estiraba una tira de 48 píxeles hasta los 672 píxeles. Eso hacía que cada linterna fuera catorce veces más ancha. Window Fit repite los adornos completos a lo largo del hueco y mantiene las esquinas en su sitio. Ambas imágenes utilizan exactamente el mismo `Window.png`.

[Espejo ZIP](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/mv/Window-Fit-MV.zip) · [Ver clip de 9.6s](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/mv/Seven-Windows-MV.mp4) · [Leer el plugin](HardcoalWindowFit.js)

## Pruébalo en tu propio inventario

1. Haz una copia de seguridad de `img/system/Window.png` de tu proyecto. Copia `Skins/pasar-malam/Window.png` en la carpeta `img/system/` de tu proyecto. Reinicia el playtest y abre el inventario.
2. Copia `js/plugins/HardcoalWindowFit.js` en la carpeta `js/plugins/` de tu proyecto. Añade **HardcoalWindowFit** en el Plugin Manager, actívalo, guarda y reinicia el playtest.
3. Abre el mismo inventario. Desactiva el plugin para volver al aspecto original.

La descarga gratuita incluye siete skins, 100 iconos y el plugin opcional para MV. **Mantén tu IconSet.png actual** si ya tienes objetos en tu juego. [Cómo añadir iconos sin desplazar los IDs](../ICONSET.es.md).

## Siete skins en una sola escena

[![Un inventario y una opción para contratar a un loro, mostrados con siete skins de ventana](Seven-Windows-MV.gif)](Seven-Windows-MV.mp4)

El loro es el icono 15 de la hoja incluida. Grabamos esta escena utilizando el runtime de la comunidad de RPG Maker MV 1.6.1. La demo utiliza la fuente Galmuri11 por separado, un diseño de inventario personalizado, diálogos y un cursor mediante script. Esos elementos son solo para la vista previa.

| Skin | Qué cambia |
|---|---|
| Pasar Malam | El cordel del farol se repite con su tamaño original. |
| [Thai Night](Night-stock.png) | [Los faroles mantienen su forma.](Night-fit.png) |
| [Cempasúchil](Marigold-stock.png) | [Guirnaldas completas bordean la parte superior.](Marigold-fit.png) |
| [Chart](Chart-stock.png) y Sumi | [Papel opaco con tinta oscura y sin contorno de texto.](Chart-fit.png) |
| Jade y Green Terminal | MV dibuja el arte original de forma habitual. |

**Fit Ornaments** y **Paper Look** se pueden desactivar de forma independiente. Ambos vienen activados por defecto. Utiliza las hojas originales; editar sus píxeles opacos puede impedir su correcta visualización. Los marcos de menos de 72 píxeles en cualquiera de sus dimensiones mantendrán el renderizado por defecto de MV. Para menús estrechos, Sawah omite el banderín superior si mide menos de 80 px. Rempah y Songkran mantienen el borde superior original si mide menos de 76 px. El plugin es exclusivo para MV. [Descarga solo las siete skins PNG para MV o MZ](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.1.0/seven-window-skins.zip).

Ejecuta el juego en un playtest de MV o desde un servidor web. Abrir un archivo HTML local puede bloquear la lectura de píxeles. El plugin compara píxeles totalmente opacos, por lo que los cambios solo en píxeles translúcidos aún pueden coincidir. Si otro plugin establece la opacidad de una ventana de tipo paper en 255, cambiar de skin puede restaurarla a 192. Desactiva Paper Look para permitir que ese plugin gestione la opacidad.

## ¿Ya tienes un pack?

Usa el Window.png que ya tienes. Haz una copia de seguridad de tu plugin antiguo y sustituye js/plugins/HardcoalWindowFit.js por el archivo de este ZIP. Mantén una única entrada en el Plugin Manager y reinicia el playtest. Tus iconos y paleta actuales se mantendrán sin cambios.

La versión 1.1 incluye estos nueve bordes adicionales para MV. El arte viene incluido en los packs. No es necesaria ninguna compra adicional si ya tienes el World Pixel UI bundle.

| Pack en la Parte 2 | Otras paletas compatibles con Fit Ornaments |
|---|---|
| 05 · Thai Night Market | Floating Market, Jasmine Leaf, Songkran |
| 06 · Indonesia Pasar Malam | Pantai, Rempah, Sawah |
| 08 · Día de Muertos | Papel, Plata, Vela |

[Mira los inventarios adaptados y compara los packs](https://reseorch-ai.com/window-fit/#palettes). La descarga gratuita sigue incluyendo siete skins y 100 iconos.

## Más paletas para el mismo inventario

Pasar Malam es gratuito. [Mira las ventanas Pantai, Rempah y Sawah](../RPG-MAKER.md#indonesia-pasar-malam) en el [pack Indonesia ($3.00 winter)](https://dlate-1201.itch.io/indonesia-pasar-malam-ui?utm_source=github&utm_medium=mv&utm_campaign=pixel_winter_1219&utm_content=indonesia-pasar-malam-ui). World Pixel UI también incluye este pack. Window Fit 1.1 también se ajusta a los bordes de estas tres paletas.

Chart es gratuito. Brass, Storm y Tropic utilizan el renderizador estándar de MV. [Compara Brass, Storm y Tropic en el mismo inventario](../RPG-MAKER.md#age-of-sail). El [pack Age of Sail en itch.io](https://dlate-1201.itch.io/age-of-sail-pixel-ui?utm_source=github&utm_medium=mv&utm_campaign=pixel_winter_1219&utm_content=age-of-sail-pixel-ui) incluye los cuatro por $3.00 durante la oferta de invierno (normalmente $6). Si ya tienes World Pixel UI, busca el archivo 07 en la Part 2. Ya lo tienes.

El arte gratuito está bajo [CC BY 4.0](../LICENSE.md). Úselo, modifíquelo y compártalo, también comercialmente, con este crédito: "Pixel UI by Gyeongmin Seo (Hardcoal Games), CC BY 4.0". Cada carpeta incluye su licencia. Consulta el [plugin header](HardcoalWindowFit.js) para los términos del código.

[Contenido del kit y checksum](kit.json) · [Detalles de las capturas](media.json)
