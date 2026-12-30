# 100 iconos gratis para RPG Maker MV y MZ

[English](ICONSET.md) · [Deutsch](ICONSET.de.md) · Español · [Bahasa Indonesia](ICONSET.id.md) · [日本語](ICONSET.ja.md) · [Português (Brasil)](ICONSET.pt-BR.md) · [ไทย](ICONSET.th.md) · [简体中文](ICONSET.zh-Hans.md)

[<img src="showcase/seo-gyeongmin.png" width="64" height="64" alt="Seo Gyeongmin">](https://www.youtube.com/watch?v=vmly34p7kMA&t=42s) **Seo Gyeongmin (서경민)** · [ReSeorch.AI](https://reseorch-ai.com/en/) · Hardcoal Games

**¿Necesitas los menús a juego?** [Compara las paletas gratuitas y de pago](README.md#world-pixel-ui-bundle) o [consulta los paquetes completos individuales](ICONS.es.md).

[![Mira cuatro menús de inventario funcionando con diferentes iconos, marcos y mascotas](showcase/World-Pixel-UI.gif)](showcase/README.md)

[**Descarga los 100 iconos en un ZIP ↓**](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/100-free-rpg-maker-icons.zip) · [Siete skins de ventana gratis](RPG-MAKER.es.md) · [Explora todas las muestras](README.es.md)

El ZIP contiene `IconSet.png`, un índice CSV y las licencias de ocho muestras gratuitas. La primera ranura está vacía. Los IDs 1–100 contienen cada uno un icono distinto. El arte gratuito está bajo [CC BY 4.0](LICENSE.md). Úselo, modifíquelo y compártalo, también comercialmente, con este crédito: "Pixel UI by Gyeongmin Seo (Hardcoal Games), CC BY 4.0".

## Encuentra una imagen

[Busca por nombre o ID de hoja](https://agents.reseorch-ai.com/pixel-hotbar#23,14,17,15,22,24) en tu navegador. Prueba `23` para el velero. **Export Godot scene** incluye los PNG seleccionados y sus licencias. [Selector sin conexión](HOTBAR.es.md#make-your-own-bar)

[**Elige uno de los 100 PNG por imagen**](ICONS.es.md) y guárdalo en su tamaño original.

[**Ver los 100 iconos con sus números**](pixel-icon-guide.pdf) · [Descarga el PDF de una página](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/pixel-icon-guide.pdf)

Abre el PDF en un lector y selecciona una imagen para descargar su PNG original. Los originales de India y retro son de 16 × 16. Los otros seis conjuntos son de 32 × 32. Cada fila enlaza a la licencia de ese conjunto.

Para resultados JSON, busca por [food](https://agents.reseorch-ai.com/api/products?q=food%20icons&max_usd=0), [Mexican sugar skull](https://agents.reseorch-ai.com/api/products?q=Mexican%20sugar%20skull&max_usd=0) o [icon 32](https://agents.reseorch-ai.com/api/products?q=icon%2032&max_usd=0). Cada resultado en `icon_matches` incluye la URL del PNG original, tamaño de archivo, suma de verificación, licencia e ID en la hoja independiente.

## Usa la hoja

**¿Empiezas con una base de datos vacía?** Haz una copia de seguridad de `img/system/IconSet.png`, coloca allí la nueva hoja y reinicia la prueba de juego. Puedes usar la hoja preconstruida sin instalar nada.

**¿Ya usas iconos?** Conserva tu hoja existente. Guarda la [herramienta de Python](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/join_icons.py) junto al ZIP. Usa Python 3.10 o superior. Cambia la primera ruta para apuntar a tu juego.

```sh
python -m pip install "Pillow>=9.1"
python join_icons.py --base "My Game/img/system/IconSet.png" 100-free-rpg-maker-icons.zip --out merged
```

## Añade iconos sin cambiar los IDs existentes

[Descarga la herramienta de Python](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/join_icons.py) · [Lee el código fuente](join_icons.py)

Conserva las imágenes ya asignadas a tus objetos. La herramienta lee tu `IconSet.png` actual, añade filas debajo y crea una **nueva carpeta** con la hoja combinada y un mapa de IDs. Se ejecuta localmente. Tu proyecto permanece intacto.

## Prueba 12 iconos gratis

Guarda [Wafu Teahouse](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/wafu-teahouse-ui-free-sample.zip) y `join_icons.py` en la misma carpeta. Abre una terminal allí. Usa Python 3.10 o superior.

```sh
python -m pip install "Pillow>=9.1"
python join_icons.py --new wafu-teahouse-ui-free-sample.zip --out teahouse
```

Abre `teahouse/IconSet.png`. La ranura 0 queda en blanco y los IDs 1–12 contienen los iconos. Usa `--new` para una prueba o un juego vacío. Para un proyecto existente, empieza con `--base`.

## Conserva los iconos de tu juego

Cambia la primera ruta a la hoja de tu proyecto. Añade tantos paquetes individuales como necesites, en el orden que quieras.

```sh
python join_icons.py --base "My Game/img/system/IconSet.png" wafu-teahouse-ui-free-sample.zip age-of-sail-pixel-ui-free-sample.zip --out combined
```

Si tu hoja original tiene 20 filas, los IDs 0–319 conservan sus imágenes. Las dos muestras añaden los IDs 320–343.

1. Consulta `combined/ids.csv` para ver el número de origen, nombre de archivo y nuevo ID. Para una hoja, el ID antiguo es la posición en esa hoja entrante.
2. Haz una copia de seguridad de la hoja existente fuera de tu proyecto. Prueba la nueva `IconSet.png` en una copia de la carpeta `img/system` del juego.
3. Reinicia la prueba de juego. Comprueba un objeto conocido y luego asigna uno de los nuevos IDs a un objeto de prueba.

### Seis ZIP gratuitos con 12 iconos cada uno

[Wafu Teahouse](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/wafu-teahouse-ui-free-sample.zip) · [Age of Sail](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/age-of-sail-pixel-ui-free-sample.zip) · [China Festival](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/china-festival-pixel-ui-free-sample.zip) · [Thai Night Market](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/thai-night-market-ui-free-sample.zip) · [Pasar Malam](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/indonesia-pasar-malam-ui-free-sample.zip) · [Día de Muertos](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/dia-de-muertos-pixel-ui-free-sample.zip)

### Usar hojas completas

El [Retro Pixel Icon Set · $2](https://reseorchai.gumroad.com/l/maker-iconset-48?utm_source=github&utm_medium=guide&utm_campaign=iconset) contiene 48 diseños en Fantasy y Amber. Usa su ZIP para Fantasy o pasa el `IconSet_amber.png` extraído para Amber. También puedes pasar ambos juntos.

El mismo conjunto está disponible en [BOOTH por ¥250](https://booth.pm/ja/items/9376250). Los IDs gratuitos 85–100 coinciden exactamente con 16 iconos Amber en un orden distinto. Si solo necesitas esos 16, la hoja gratuita ya los incluye. Comprueba los IDs de ranura antes de reemplazar una hoja existente.

```sh
python join_icons.py --base "My Game/img/system/IconSet.png" maker-iconset-48.zip --out retro
```

Una hoja completa conserva su relleno. En una base de 20 filas, el primer diseño cae en 321 porque la hoja entrante tiene la ranura 0 vacía. Usa el mapa para ver dónde quedó cada icono visible.

#### IDs de hoja independiente para los 16 iconos compartidos

Free sheet ID es la ranura en la `IconSet.png` gratuita. Amber ID es la ranura en la `IconSet_amber.png` independiente. Ninguno es un ID después de que `join_icons.py` añada filas.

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
## Formatos de archivo y automatización

- Hojas estándar de 512px de ancho con 16 columnas de cuadros de 32px. La herramienta limita la altura de salida a 8192px. Las cuadrículas personalizadas necesitan otro diseño.
- Cada ZIP usa un `IconSet.png` o, si no existe, los PNG de `sprites/icons/`. Descomprime primero los paquetes externos. Elige un PNG individual directamente si un ZIP contiene varias hojas.
- Para iconos sueltos, pasa una carpeta con PNGs de 32×32 o 16×16. Los archivos se cargan en orden alfabético. Los iconos pequeños se escalan con muestreo de vecino más cercano.
- Reemplaza `--out combined` por `--dry-run` para obtener JSON en stdout sin crear archivos. Una ejecución normal guarda el mismo mapa en `ids.json`, incluyendo los hashes de archivo de la base y la salida. Los números de origen empiezan en 1. Las celdas vacías no tienen entrada.
- Cada ejecución requiere una carpeta de destino nueva. Para cambiar la selección, vuelve a ejecutar desde tu base original. La herramienta comprueba entradas completas idénticas dentro de una misma ejecución. No busca duplicados dentro de una combinación anterior.

Probamos el dibujado de iconos de RPG Maker MV frente a los píxeles originales en 64 ranuras existentes y los 100 iconos nuevos. Una prueba aparte cubrió 386 incorporaciones de paquetes mixtos. Para MZ, comprueba que tu [IconSet.png](https://rpgmakerofficial.com/product/MZ_help-en/01_11_01.html) utilice la cuadrícula anterior. Nuestra prueba en tiempo de ejecución cubrió solo MV.

Conserva la licencia original de cada recurso. Usa el arte combinado en tu juego conforme a esos términos. No subas hojas combinadas que contengan recursos restringidos a repositorios públicos.
