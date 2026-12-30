# 100 ไอคอนฟรีสำหรับ RPG Maker MV และ MZ

[English](ICONSET.md) · [Deutsch](ICONSET.de.md) · [Español](ICONSET.es.md) · [Bahasa Indonesia](ICONSET.id.md) · [日本語](ICONSET.ja.md) · [Português (Brasil)](ICONSET.pt-BR.md) · ไทย · [简体中文](ICONSET.zh-Hans.md)

[<img src="showcase/seo-gyeongmin.png" width="64" height="64" alt="Seo Gyeongmin">](https://www.youtube.com/watch?v=vmly34p7kMA&t=42s) **Seo Gyeongmin (서경민)** · [ReSeorch.AI](https://reseorch-ai.com/en/) · Hardcoal Games

**ต้องการเมนูที่เข้าชุดกันไหม?** [เปรียบเทียบพาเลตฟรีและแบบชำระเงิน](README.md#world-pixel-ui-bundle) หรือ [ดูแพ็กเต็มแยกเดี่ยว](ICONS.th.md)

[![ดูเมนูช่องเก็บของจริงทั้งสี่แบบพร้อมไอคอน กรอบ และมาสคอตที่แตกต่างกัน](showcase/World-Pixel-UI.gif)](showcase/README.md)

[**ดาวน์โหลดไอคอนทั้งหมด 100 ชิ้นในไฟล์ ZIP เดียว ↓**](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/100-free-rpg-maker-icons.zip) · [เจ็ดสกินหน้าต่างฟรี](RPG-MAKER.th.md) · [ดูตัวอย่างทั้งหมด](README.md)

ในไฟล์ ZIP ประกอบด้วย `IconSet.png` ดัชนี CSV และใบอนุญาตสำหรับตัวอย่างฟรีทั้งแปดชุด ช่องแรกเว้นว่างไว้ ID 1–100 แต่ละช่องมีไอคอนที่แตกต่างกัน รูปภาพที่ไม่มีค่าใช้จ่ายอยู่ภายใต้เงื่อนไข [CC BY 4.0](LICENSE.md). คุณสามารถนำไปใช้ ดัดแปลง และเผยแพร่ต่อ รวมถึงเพื่อการค้าได้ โดยต้องระบุเครดิตดังนี้: "Pixel UI by Gyeongmin Seo (Hardcoal Games), CC BY 4.0"

## ค้นหารูปภาพเดี่ยว

[ค้นหาด้วยชื่อหรือ ID แผ่น](https://agents.reseorch-ai.com/pixel-hotbar#23,14,17,15,22,24) ในเบราว์เซอร์ของคุณ ลองพิมพ์ `23` สำหรับเรือใบสูง **Export Godot scene** จะรวมไฟล์ PNG ที่เลือกและใบอนุญาตไว้ให้ [ตัวเลือกออฟไลน์](HOTBAR.th.md#make-your-own-bar)

[**เลือกหนึ่งใน 100 PNG จากรูปภาพ**](ICONS.th.md) แล้วบันทึกในขนาดต้นฉบับ

[**ดูไอคอนทั้งหมด 100 ชิ้นพร้อมหมายเลข**](pixel-icon-guide.pdf) · [ดาวน์โหลด PDF หน้าเดียว](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/pixel-icon-guide.pdf)

เปิด PDF ในโปรแกรมอ่านแล้วเลือกรูปภาพเพื่อดาวน์โหลดไฟล์ PNG ต้นฉบับ ไอคอนต้นฉบับของอินเดียและเรโทรมีขนาด 16 × 16 ส่วนอีกหกชุดมีขนาด 32 × 32 แต่ละแถวมีลิงก์ไปยังใบอนุญาตของชุดนั้น

สำหรับผลลัพธ์ JSON ค้นหาด้วย [food](https://agents.reseorch-ai.com/api/products?q=food%20icons&max_usd=0), [Mexican sugar skull](https://agents.reseorch-ai.com/api/products?q=Mexican%20sugar%20skull&max_usd=0) หรือ [icon 32](https://agents.reseorch-ai.com/api/products?q=icon%2032&max_usd=0) ผลลัพธ์แต่ละรายการใน `icon_matches` จะมี URL ของ PNG ต้นฉบับ ขนาดไฟล์ checksum ใบอนุญาต และ ID บนแผ่นแยกเดี่ยว

## ใช้งานแผ่นไอคอน

**เริ่มจากฐานข้อมูลว่างใช่ไหม?** สำรองไฟล์ `img/system/IconSet.png` วางแผ่นใหม่ลงไป แล้วเริ่มทดสอบเล่นใหม่ คุณสามารถใช้แผ่นที่สร้างไว้แล้วได้ทันทีโดยไม่ต้องติดตั้งอะไรเพิ่มเติม

**ใช้ไอคอนอยู่แล้วใช่ไหม?** เก็บแผ่นเดิมของคุณไว้ บันทึก[เครื่องมือ Python](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/join_icons.py) ไว้ข้างไฟล์ ZIP ใช้ Python 3.10 ขึ้นไป เปลี่ยนพาธแรกให้ชี้ไปยังเกมของคุณ

```sh
python -m pip install "Pillow>=9.1"
python join_icons.py --base "My Game/img/system/IconSet.png" 100-free-rpg-maker-icons.zip --out merged
```

## เพิ่มไอคอนโดยไม่เปลี่ยน ID เดิม

[ดาวน์โหลดเครื่องมือ Python](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/join_icons.py) · [อ่านซอร์สโค้ด](join_icons.py)

เก็บรูปภาพที่กำหนดไว้กับไอเท็มของคุณไว้ตามเดิม เครื่องมือจะอ่านไฟล์ `IconSet.png` ปัจจุบันของคุณ เพิ่มแถวใหม่ต่อท้ายด้านล่าง และสร้าง**โฟลเดอร์ใหม่**ที่มีแผ่นรวมและแผนผัง ID ทำงานในเครื่องของคุณ โปรเจกต์เดิมจะไม่ถูกแก้ไข

## ทดลองใช้ 12 ไอคอนฟรี

บันทึก [Wafu Teahouse](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/wafu-teahouse-ui-free-sample.zip) และ `join_icons.py` ไว้ในโฟลเดอร์เดียวกัน เปิดเทอร์มินัลที่นั่น ใช้ Python 3.10 ขึ้นไป

```sh
python -m pip install "Pillow>=9.1"
python join_icons.py --new wafu-teahouse-ui-free-sample.zip --out teahouse
```

เปิด `teahouse/IconSet.png` ช่อง 0 จะเว้นว่างไว้และ ID 1–12 จะมีไอคอน ใช้ `--new` สำหรับการทดลองหรือเกมใหม่ที่ยังว่าง สำหรับโปรเจกต์ที่มีอยู่แล้ว ให้เริ่มด้วย `--base`

## เก็บไอคอนเดิมของเกมไว้

เปลี่ยนพาธแรกเป็นแผ่นของโปรเจกต์คุณ เพิ่มแพ็กแยกเดี่ยวได้มากเท่าที่ต้องการ ตามลำดับที่คุณต้องการ

```sh
python join_icons.py --base "My Game/img/system/IconSet.png" wafu-teahouse-ui-free-sample.zip age-of-sail-pixel-ui-free-sample.zip --out combined
```

หากแผ่นต้นฉบับของคุณมี 20 แถว ID 0–319 จะยังเก็บรูปภาพเดิมไว้ ตัวอย่างทั้งสองชุดจะเพิ่ม ID 320–343

1. ตรวจสอบ `combined/ids.csv` เพื่อดูหมายเลขต้นทาง ชื่อไฟล์ และ ID ใหม่ สำหรับแผ่นไอคอน ID เดิมคือตำแหน่งบนแผ่นที่นำเข้า
2. สำรองแผ่นเดิมไว้นอกโปรเจกต์ของคุณ ทดสอบ `IconSet.png` ใหม่ในสำเนาโฟลเดอร์ `img/system` ของเกม
3. เริ่มทดสอบเล่นใหม่ ตรวจสอบไอเท็มที่คุ้นเคย จากนั้นกำหนดหนึ่งใน ID ใหม่ให้กับไอเท็มทดสอบ

### หกไฟล์ ZIP ฟรีที่มีชุดละ 12 ไอคอน

[Wafu Teahouse](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/wafu-teahouse-ui-free-sample.zip) · [Age of Sail](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/age-of-sail-pixel-ui-free-sample.zip) · [China Festival](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/china-festival-pixel-ui-free-sample.zip) · [Thai Night Market](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/thai-night-market-ui-free-sample.zip) · [Pasar Malam](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/indonesia-pasar-malam-ui-free-sample.zip) · [Día de Muertos](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/dia-de-muertos-pixel-ui-free-sample.zip)

### การใช้งานแผ่นเต็ม

ชุด [Retro Pixel Icon Set · $2](https://reseorchai.gumroad.com/l/maker-iconset-48?utm_source=github&utm_medium=guide&utm_campaign=iconset) มี 48 ดีไซน์ในธีม Fantasy และ Amber ใช้ไฟล์ ZIP สำหรับ Fantasy หรือระบุไฟล์ `IconSet_amber.png` ที่แตกแล้วสำหรับ Amber คุณสามารถส่งทั้งสองอย่างพร้อมกันได้

ชุดเดียวกันมีวางจำหน่ายบน [BOOTH ราคา ¥250](https://booth.pm/ja/items/9376250) ID ฟรี 85–100 ตรงกับไอคอน Amber 16 ชิ้นทุกประการในลำดับที่ต่างกัน หากคุณต้องการเพียง 16 ชิ้นนี้ แผ่นฟรีมีให้ครบแล้ว ตรวจสอบ ID ช่องก่อนแทนที่แผ่นที่มีอยู่

```sh
python join_icons.py --base "My Game/img/system/IconSet.png" maker-iconset-48.zip --out retro
```

แผ่นเต็มจะยังคงระยะขอบเดิม บนฐาน 20 แถว ดีไซน์แรกจะอยู่ที่ 321 เนื่องจากแผ่นที่นำเข้ามีช่อง 0 ว่าง ใช้แผนผังเพื่อดูว่าไอคอนที่มองเห็นได้แต่ละชิ้นไปอยู่ที่ใด

#### ID แผ่นแยกเดี่ยวสำหรับไอคอนที่ใช้ร่วมกัน 16 ชิ้น

Free sheet ID คือช่องบนแผ่น `IconSet.png` ฟรี Amber ID คือช่องบนแผ่น `IconSet_amber.png` แยกเดี่ยว ทั้งสองไม่ใช่ ID หลังจากที่ `join_icons.py` เพิ่มแถวแล้ว

| Free sheet ID | Amber ID | Icon |
|---:|---:|:---|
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

## รูปแบบไฟล์และการทำงานอัตโนมัติ

- แผ่นมาตรฐานกว้าง 512px มี 16 คอลัมน์ ช่องสี่เหลี่ยมขนาด 32px เครื่องมือจำกัดความสูงเอาต์พุตไว้ที่ 8192px ตารางแบบกำหนดเองต้องใช้เลย์เอาต์อื่น
- แต่ละ ZIP ใช้ `IconSet.png` หนึ่งไฟล์ หรือหากไม่มีจะใช้ไฟล์ PNG ใน `sprites/icons/` แตกไฟล์บันเดิลชั้นนอกก่อน เลือกไฟล์ PNG เดี่ยวโดยตรงหาก ZIP มีหลายแผ่น
- สำหรับไอคอนแยกไฟล์ ให้ระบุโฟลเดอร์ที่มี PNG ขนาด 32×32 หรือ 16×16 ไฟล์จะโหลดตามลำดับชื่อ ไอคอนขนาดเล็กจะขยายด้วยวิธี nearest-neighbor
- แทนที่ `--out combined` ด้วย `--dry-run` เพื่อดูผลลัพธ์ JSON บน stdout โดยไม่สร้างไฟล์ การรันปกติจะบันทึกแผนผังเดียวกันไว้ใน `ids.json` รวมถึงแฮชไฟล์ของฐานและเอาต์พุต หมายเลขต้นทางเริ่มที่ 1 ช่องว่างจะไม่มีรายการในแผนผัง
- การรันแต่ละครั้งต้องระบุปลายทางใหม่ หากต้องการเปลี่ยนตัวเลือก ให้รันใหม่จากฐานต้นฉบับของคุณ เครื่องมือจะตรวจสอบอินพุตที่เหมือนกันทั้งชุดในการรันครั้งเดียว แต่จะไม่ค้นหาไฟล์ซ้ำภายในไฟล์ที่รวมไว้ก่อนนี้

เราทดสอบการวาดไอคอนของ RPG Maker MV เทียบกับพิกเซลต้นฉบับสำหรับช่องเดิม 64 ช่องและไอคอนใหม่ทั้งหมด 100 ชิ้น การทดสอบแยกอีกรอบครอบคลุมการเพิ่ม 386 ชิ้นจากแพ็กผสม สำหรับ MZ โปรดตรวจสอบว่า [IconSet.png](https://rpgmakerofficial.com/product/MZ_help-en/01_11_01.html) ของคุณใช้ตารางด้านบน การทดสอบรันไทม์ของเราครอบคลุมเฉพาะ MV เท่านั้น

รักษาใบอนุญาตต้นฉบับสำหรับแอสเซ็ตแต่ละชิ้น ใช้อาร์ตเวิร์กที่รวมแล้วในเกมของคุณตามเงื่อนไขเหล่านั้น ห้ามนำแผ่นรวมที่มีแอสเซ็ตที่ถูกจำกัดสิทธิ์ไปอัปโหลดในที่เก็บสาธารณะ
