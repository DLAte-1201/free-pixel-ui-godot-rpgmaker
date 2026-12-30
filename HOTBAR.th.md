# ฮ็อตบาร์พิกเซลฟรีสำหรับ Godot 4

[English](HOTBAR.md) · [Deutsch](HOTBAR.de.md) · [Español](HOTBAR.es.md) · [Bahasa Indonesia](HOTBAR.id.md) · [日本語](HOTBAR.ja.md) · [Português (Brasil)](HOTBAR.pt-BR.md) · ไทย · [简体中文](HOTBAR.zh-Hans.md)

[![ช่องเก็บของหกช่องใน Godot ตัวเลือกจะเลื่อนผ่านเสบียงเรือ ตลาดกลางคืนไทย โรงน้ำชาญี่ปุ่น และเมนูเรโทร](previews/runtime/godot-hotbars.gif)](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/pixel-hotbars-godot.zip)

**[ดาวน์โหลดฉาก Godot ทั้งสี่ฉาก](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/pixel-hotbars-godot.zip)** · [แก้ไขแถบออนไลน์](https://agents.reseorch-ai.com/pixel-hotbar) · [ตัวเลือกออฟไลน์](#make-your-own-bar) · [ดูทั้งหมด 100 ไอคอน](ICONS.th.md)

แตกไฟล์โปรเจกต์ นำเข้า `project.godot` แล้วกด **F5** คลิกที่ช่อง เลื่อนด้วยปุ่มลูกศร จากนั้นกด Space หรือ Enter ขอบสีทองจะแสดงตำแหน่งที่เลือก เกมของคุณเป็นผู้กำหนดว่าไอเท็มที่เลือกจะทำงานอย่างไร

## นำไปใช้ในเกมของคุณ

คัดลอกโฟลเดอร์จาก `ui/panels/` ไปยังโปรเจกต์ Godot ของคุณ เปิดไฟล์ `Hotbar.tscn` หรือเพิ่มเป็น child ของ Control แถบหกช่องแต่ละแถบมีขนาด 464 × 86 พิกเซล เก็บโฟลเดอร์ `icons` ไว้ข้างกัน ทุกช่องเป็น Button มาตรฐาน เชื่อมต่อสัญญาณ `pressed` เข้ากับลอจิกไอเท็มของคุณเอง

| โฟลเดอร์ | ไอคอนฟรีหกชิ้น | แพ็กเต็มเสริม |
|---|---|---|
| sail · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#23,14,17,15,22,24) | เรือใบสูง, เข็มทิศ, แผนที่เดินเรือ, นกแก้ว, กล้องส่องทางไกล, หีบสมบัติ | [Age of Sail](https://dlate-1201.itch.io/age-of-sail-pixel-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |
| thai · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#48,42,40,43,37,47) | รถตุ๊กตุ๊ก, ข้าวเหนียวมะม่วง, ช้าง, ตะกร้า, ก๋วยเตี๋ยวเรือ, ชาเย็น | [Thai Night Market](https://reseorchai.gumroad.com/l/thai-night-market-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |
| wafu · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#8,2,5,6,12,3) | โคมกระดาษ, เบนโตะ, ปลาคาร์ป, แมวกวัก, กาน้ำชา, ดังโงะ | [Wafu Teahouse](https://dlate-1201.itch.io/wafu-teahouse-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |
| retro · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#89,91,93,96,97,100) | กระเป๋า, หนังสือ, แชต, นาฬิกา, เหรียญ, ธง | [Retro Pixel UI](https://dlate-1201.itch.io/retro-pixel-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |

โปรเจกต์ตัวอย่างทำงานได้โดยไม่ต้องใช้ปลั๊กอินหรือสคริปต์ เราบันทึกการเลือกทั้ง 24 รายการใน Godot 4.7.2 และจับเวลาลูปสำหรับหน้านี้

<a id="make-your-own-bar"></a>

## สร้างแถบของคุณเอง

[สร้างฮ็อตบาร์ในเบราว์เซอร์ของคุณ](https://agents.reseorch-ai.com/pixel-hotbar) เลือกช่อง แตะไอคอน แล้วส่งออกเป็น ZIP คัดลอกโฟลเดอร์ PixelHotbar ไปยังโปรเจกต์ Godot 4.3+ ของคุณ ภายในมีฉาก ไฟล์ PNG ที่คุณเลือก และใบอนุญาต เบราว์เซอร์จะสร้างไฟล์บนอุปกรณ์ของคุณโดยตรง ไม่ต้องลงชื่อเข้าใช้หรืออัปโหลด

**[รับตัวเลือกออฟไลน์](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/pixel-ui-icons.zip)** พร้อมไฟล์ PNG ฟรีต้นฉบับ 100 ไฟล์และใบอนุญาต แตกไฟล์ เปิดโฟลเดอร์ `pixel-ui-icons` แล้วรันคำสั่งเหล่านี้ด้วย Python 3.10 ขึ้นไป ไม่จำเป็นต้องติดตั้งแพ็กเกจ Python มีบัญชีเกม หรือใช้บริการออนไลน์

```sh
python scripts/pick.py --list
python scripts/pick.py --theme sail "tall ship" compass "sea chart" parrot spyglass "treasure chest" --godot --out harbor
```

คำสั่งที่สองจะสร้างแถบที่แสดงเป็นแถบแรกในคลิป ใช้ได้ตั้งแต่หนึ่งถึงแปดช่อง ปลายทางต้องเป็นโฟลเดอร์ใหม่ ละเว้น `--godot` เพื่อส่งออกเฉพาะไฟล์ PNG ใบอนุญาต และดัชนี JSON ไฟล์ PNG ต้นฉบับแต่ละไฟล์ยังคงความละเอียด 16 × 16 หรือ 32 × 32

สำหรับ **RPG Maker MV และ MZ** ให้อ่านค่า `sheet_id` ในไฟล์ `selection.json` แถบ harbor ใช้ ID **23, 14, 17, 15, 22, 24** บน[แผ่นฟรี](ICONSET.th.md)ของเรา ให้ใช้ ID ใหม่หากคุณนำไปต่อท้ายแผ่นอื่น

## ในแพ็กมีวาฬไหม?

```sh
python scripts/pick.py --theme sail --show-packs whale
```

วาฬเป็นหนึ่งใน 48 ไอคอนใน[แพ็ก Age of Sail (ราคาปกติ US$6)](https://dlate-1201.itch.io/age-of-sail-pixel-ui?utm_source=github&utm_medium=example&utm_campaign=pixel_hotbars) ไอคอนทางทะเลฟรีทั้ง 12 ชิ้นรวมถึงเรือและนกแก้ว แพ็กเต็มยังรวมอยู่ในส่วนที่ 2 ของ [World Pixel UI Bundle](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=example&utm_campaign=pixel_hotbars) ในไฟล์ 07 ซื้อเพียงครั้งเดียวก็พอ

มีแพ็กนี้อยู่แล้วใช่ไหม? ระบุไฟล์ ZIP ต้นฉบับของคุณในเครื่อง แล้วแทนที่พาธในคำสั่งนี้

```sh
python scripts/pick.py --theme sail compass whale parrot --owned "age-of-sail-pixel-ui-4-palettes.zip" --godot --out wharf
```

ตัวเลือกจะจดจำแพ็กแยกต้นฉบับ บันเดิลเต็ม และไฟล์ ZIP ทั้งสองส่วนด้วย checksum ใส่ `--owned` ซ้ำสำหรับหลายไฟล์ ไฟล์เก็บถาวรที่ใหม่กว่าหรือถูกบีบอัดใหม่อาจไม่ถูกจดจำ ไฟล์ฟรีจะได้รับความสำคัญก่อน สำหรับตัวเลือกเพิ่มเติม ตัวเลือกจะใช้หนึ่งพาเลตต่อแพ็ก ไฟล์ดาวน์โหลดสาธารณะไม่มีไอคอนที่ต้องชำระเงิน

## ใช้งานร่วมกับผู้ช่วย AI

[Agent Skill](skills/pixel-ui-icons/SKILL.md) ใช้ตัวเลือกออฟไลน์ตัวเดียวกัน จากโฟลเดอร์โปรเจกต์ของคุณ ให้ใช้ [skills CLI](https://skills.sh/docs) เพื่อดึงตัวเลือก ไอคอน 100 ชิ้น และใบอนุญาตมาในไฟล์เก็บถาวรขนาด 97 KB เพียงไฟล์เดียว

```sh
npx skills add https://agents.reseorch-ai.com --skill pixel-ui-icons
```

[ตรวจสอบ digest ของไฟล์](https://agents.reseorch-ai.com/.well-known/agent-skills/index.json) · [เปรียบเทียบช่องเก็บของทั้งสี่](showcase/README.md)

สำหรับการติดตั้งผ่าน GitHub ให้ใช้ `npx skills add DLAte-1201/free-pixel-ui-godot-rpgmaker --skill pixel-ui-icons` ทั้งสองแหล่งให้ไฟล์ชุดเดียวกัน

> Use $pixel-ui-icons to make a six-slot Godot hotbar with a tall ship, compass, sea chart, parrot, spyglass and treasure chest. Use free nautical art, keep this order and put the result in a new folder.

ตัวเลือกจะไม่ส่งชื่อไฟล์หรือคำค้นหาของคุณออกไปที่ใด การติดตั้งผ่าน CLI จะใช้เครือข่าย ลิงก์ร้านค้าเสริมจะแนบแท็กแคมเปญไว้ด้วย

ReSeorch.AI เป็นผู้จำหน่ายแพ็กเต็ม เราสร้างฉาก เครื่องมือ และงานศิลปะโดยมี AI ช่วยเหลือ รูปภาพที่ไม่มีค่าใช้จ่ายอยู่ภายใต้เงื่อนไข [CC BY 4.0](LICENSE.md). คุณสามารถนำไปใช้ ดัดแปลง และเผยแพร่ต่อ รวมถึงเพื่อการค้าได้ โดยต้องระบุเครดิตดังนี้: "Pixel UI by Gyeongmin Seo (Hardcoal Games), CC BY 4.0" ประกาศต้นฉบับในแต่ละโฟลเดอร์ครอบคลุมถึงงานศิลปะนั้น
