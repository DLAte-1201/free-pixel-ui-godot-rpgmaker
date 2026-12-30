# Godot · Amber CRT

▶ [**World Pixel UI Kit: ลองเดโมผ่านเบราว์เซอร์**](https://reseorch-ai.com/pixel-ui-kit/?utm_source=github&utm_medium=godot&utm_campaign=ui_kit) (Godot 4) · [Gumroad](https://reseorchai.gumroad.com/l/world-pixel-ui-kit?utm_source=github&utm_medium=godot&utm_campaign=ui_kit)

[<img src="showcase/seo-gyeongmin.png" width="64" height="64" alt="Seo Gyeongmin">](https://www.youtube.com/watch?v=vmly34p7kMA&t=42s) **Seo Gyeongmin (서경민)** · [ReSeorch.AI](https://reseorch-ai.com/en/) · Hardcoal Games

ราคา Winter Sale บน itch.io จะสิ้นสุดในวันที่ January 5, 2027 เวลา 15:00 UTC โดย Single packs จะกลับไปที่ราคา $6

![ปุ่มใน Godot เปลี่ยนสถานะเมื่อ hover และกด ส่วน checkbox สำหรับ Music และ Subtitles สามารถเปิด-ปิดได้](previews/runtime/amber-controls.gif)

[**ดาวน์โหลด ZIP ฟรี**](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.1.0/amber-godot-project.zip) · [ซอร์สโค้ด](samples/retro-pixel-ui-godot) · [ภาพนิ่ง](previews/runtime/amber.png)

แตกไฟล์แล้วนำเข้า `project.godot` ใน Godot 4.3+ จากนั้นกด **F5** ลองติ๊กเลือก **Subtitles** ในเมนูตัวอย่าง

กำลังทำระบบ Inventory อยู่ใช่ไหม? [แก้ไข retro hotbar ผ่านเบราว์เซอร์](https://agents.reseorch-ai.com/pixel-hotbar#89,91,93,96,97,100) และ export scene ไปใช้ได้ฟรี หรือ [ลองเลือกใช้ hotbar แบบสำเร็จรูป 4 แบบ](HOTBAR.th.md)

## วิธีข้าม Control ที่ถูก Disable ด้วยปุ่ม Tab ใน Godot 4

ลองทดสอบสิ่งนี้ในสำเนาของ [ฉากตัวอย่าง Amber](samples/retro-pixel-ui-godot/addons/retro_pixel_ui_free/demo.tscn) ในตัวอย่างต้นฉบับ Control ทั้งสองที่ถูก dim ไว้จะยังคงได้รับ keyboard focus อยู่ คุณสามารถกดข้ามพวกมันได้โดยไม่ต้องแก้ไข artwork

1. ภายใต้ `Margin/Root/Controls` ให้เลือก `Buttons/Disabled` และ `Checks/CheckDisabled`
2. ใน Inspector ให้ตั้งค่า **Focus → Mode** เป็น **None** สำหรับทั้งสองตัว โดยไม่ต้องแก้ไข control อื่นๆ [โหมดการโฟกัสของ Godot](https://docs.godotengine.org/en/stable/classes/class_control.html#enum-control-focusmode) จะเป็นตัวกำหนดว่า control ใดสามารถรับ focus ได้บ้าง
3. รัน scene, เลือกโฟกัสที่ **Button** แล้วกด Tab สี่ครั้ง ผลลัพธ์ที่ควรจะเป็นคือ **Toggled → Music → Subtitles → Button** การกด Shift+Tab จะพาคุณย้อนกลับไปที่ **Subtitles** และกด Enter เพื่อสลับค่า (toggle)

เราทดสอบลำดับการโฟกัสนี้ใน Godot 4.7.2 โดย GIF ด้านบนแสดงการควบคุมด้วยเมาส์แบบดั้งเดิม ส่วนโปรเจกต์ฟรีมีทุกอย่างที่จำเป็นสำหรับแบบฝึกหัดนี้ครบถ้วน

ดูพาเลทสีเพิ่มเติมอีก 3 แบบได้ที่ [Retro Pixel UI](https://dlate-1201.itch.io/retro-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=amber_keyboard_1220&utm_content=retro-pixel-ui) สำหรับแพ็กทั้งหมดทั้ง 8 แพ็กและโบนัสภาษาเกาหลี ดูได้ที่ [World Pixel UI Bundle](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=godot&utm_campaign=amber_keyboard_1220&utm_content=world-pixel-ui-bundle)

## นำไปใช้ในเกมของคุณ

คัดลอก `addons/retro_pixel_ui_free` ไปไว้ในโฟลเดอร์ `addons` ของโปรเจกต์คุณ ตั้งค่า **Theme** ของ Control ตัวหลักเป็น `amber.tres` และตั้งค่า **Texture Filter** เป็น **Nearest** โดย Button, CheckBox และ Label จะใช้ธีมตามตัวหลักโดยอัตโนมัติ แนะนำให้ใช้พื้นหลังสีเข้ม

โปรเจกต์เวอร์ชันฟรีประกอบด้วย Galmuri11, ไอคอน 16 แบบ และเคอร์เซอร์ 2 แบบ [อนุญาตให้ใช้ในเกมเชิงพาณิชย์ได้](samples/retro-pixel-ui-godot/addons/retro_pixel_ui_free/LICENSE.txt) โปรดเก็บ [ใบอนุญาตฟอนต์](samples/retro-pixel-ui-godot/addons/retro_pixel_ui_free/fonts/OFL.txt) ไว้คู่กับฟอนต์ รูปภาพที่ไม่มีค่าใช้จ่ายอยู่ภายใต้เงื่อนไข [CC BY 4.0](LICENSE.md). คุณสามารถนำไปใช้ ดัดแปลง และเผยแพร่ต่อ รวมถึงเพื่อการค้าได้ โดยต้องระบุเครดิตดังนี้: "Pixel UI by Gyeongmin Seo (Hardcoal Games), CC BY 4.0"

เราบันทึกการคลิกผ่านสคริปต์ใน Godot 4.7.2 ไฟล์ที่ดาวน์โหลดไม่ต้องใช้สคริปต์หรือปลั๊กอินใดๆ [วิธีที่เราใช้ AI ในการสร้างแพ็กนี้](samples/retro-pixel-ui-godot/addons/retro_pixel_ui_free/README.txt)

## 34 ธีม Godot

[Retro Pixel UI · $3.00 winter](https://dlate-1201.itch.io/retro-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=retro-pixel-ui) เพิ่ม Fantasy, Green Terminal และ Ice LCD เข้าไปใน Amber [เปรียบเทียบทั้ง 4 แบบ](#retro-pixel-ui).

[World Pixel UI Bundle · USD 9](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=bundle) รวมแพ็กทั้งหมด 8 แบบ พร้อมกับ Hanji และ Dancheong

[Bundle บน Gumroad](https://reseorchai.gumroad.com/l/world-pixel-ui-bundle?utm_source=github&utm_medium=demo&utm_campaign=amber_crt&utm_content=bundle) · [ดูตัวอย่างการเคลื่อนไหวของ mascots และ inventory](README.md#world-pixel-ui-bundle)

ธีมแบบชำระเงินด้านล่างนี้ใช้เมนูขนาด 240 × 112 แบบเดียวกันใน Godot 4.7.2 โดยแต่ละธีมจะมี Panel background ของตัวเอง ส่วนคอนโทรลที่ถูกทำให้จางลง (Dimmed) จะถูกปิดการใช้งาน

สำหรับธีมแบบชำระเงิน ให้คัดลอกโฟลเดอร์ทั้งหมดจาก `godot/` ไปยัง root ของโปรเจกต์ แนะนำให้ใช้ Panel วางไว้ด้านหลังคอนโทรล เพื่อให้อ่านข้อความได้ชัดเจนเมื่อใช้กับพาเลทสีโทนสว่าง

[ปุ่มและเคอร์เซอร์](PARTS.th.md) · [เปรียบเทียบราคา](README.md#compare-prices) · [สกิน RPG Maker](RPG-MAKER.th.md) · [ตัวอย่างทั้งหมด](README.md)

[Retro Pixel UI](#retro-pixel-ui) · [Korean Dancheong](#korean-dancheong) · [Age of Sail](#age-of-sail) · [India Festival](#india-festival) · [China Festival](#china-festival) · [Wafu Teahouse](#wafu-teahouse) · [Thai Night Market](#thai-night-market) · [Indonesia Pasar Malam](#indonesia-pasar-malam) · [Día de Muertos](#día-de-muertos)

## Retro Pixel UI

[Amber demo ฟรี](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.1.0/amber-godot-project.zip) · [Full pack · $3.00 ราคาช่วง winter บน itch.io](https://dlate-1201.itch.io/retro-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=retro-pixel-ui)

ติดตั้งไว้ที่ `res://retro_ui/`

| **Amber CRT** · `amber.tres` | **Fantasy** · `fantasy.tres` |
|:--|:--|
| [![Amber CRT ใน Godot](previews/compare/godot/retro-amber.png)](previews/compare/godot/retro-amber.png) | [![Fantasy ใน Godot](previews/compare/godot/retro-fantasy.png)](previews/compare/godot/retro-fantasy.png) |

| **Green Terminal** · `green.tres` | **Ice LCD** · `ice.tres` |
|:--|:--|
| [![Green Terminal ใน Godot](previews/compare/godot/retro-green.png)](previews/compare/godot/retro-green.png) | [![Ice LCD ใน Godot](previews/compare/godot/retro-ice.png)](previews/compare/godot/retro-ice.png) |

## Korean Dancheong

เฉพาะใน Bundle เท่านั้น · [World Pixel UI Bundle · USD 9](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=world-pixel-ui-bundle) · [Gumroad](https://reseorchai.gumroad.com/l/world-pixel-ui-bundle?utm_source=github&utm_medium=readme&utm_campaign=world_pixel_ui) · [ชมการเคลื่อนไหวของ mascots และ inventory](README.md#world-pixel-ui-bundle)

ติดตั้งไว้ที่ `res://korea_bonus/`

| **Dancheong** · `dancheong.tres` | **Hanji** · `hanji.tres` |
|:--|:--|
| [![Dancheong ใน Godot](previews/compare/godot/korea-dancheong.png)](previews/compare/godot/korea-dancheong.png) | [![Hanji ใน Godot](previews/compare/godot/korea-hanji.png)](previews/compare/godot/korea-hanji.png) |

## Age of Sail

[ตัวอย่าง PNG ฟรี](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/age-of-sail-pixel-ui-free-sample.zip) · [แพ็กเต็ม · $3.00 ช่วง winter บน itch.io](https://dlate-1201.itch.io/age-of-sail-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=age-of-sail-pixel-ui)

ติดตั้งไว้ที่ `res://sail_ui/`

| **Brass** · `brass.tres` | **Chart** · `chart.tres` |
|:--|:--|
| [![Brass ใน Godot](previews/compare/godot/sail-brass.png)](previews/compare/godot/sail-brass.png) | [![Chart ใน Godot](previews/compare/godot/sail-chart.png)](previews/compare/godot/sail-chart.png) |

| **Storm** · `storm.tres` | **Tropic** · `tropic.tres` |
|:--|:--|
| [![Storm ใน Godot](previews/compare/godot/sail-storm.png)](previews/compare/godot/sail-storm.png) | [![Tropic ใน Godot](previews/compare/godot/sail-tropic.png)](previews/compare/godot/sail-tropic.png) |

## เทศกาลอินเดีย

[ตัวอย่าง PNG ฟรี](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/india-festival-pixel-ui-free-sample.zip) · [แพ็กเต็ม · $3.00 winter บน itch.io](https://dlate-1201.itch.io/india-festival-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=india-festival-pixel-ui)

ติดตั้งไว้ที่ `res://india_ui/`

| **Ganesh Chaturthi** · `chaturthi.tres` | **Diwali** · `diwali.tres` |
|:--|:--|
| [![Ganesh Chaturthi ใน Godot](previews/compare/godot/india-chaturthi.png)](previews/compare/godot/india-chaturthi.png) | [![Diwali ใน Godot](previews/compare/godot/india-diwali.png)](previews/compare/godot/india-diwali.png) |

| **Holi** · `holi.tres` | **Temple** · `temple.tres` |
|:--|:--|
| [![Holi ใน Godot](previews/compare/godot/india-holi.png)](previews/compare/godot/india-holi.png) | [![Temple ใน Godot](previews/compare/godot/india-temple.png)](previews/compare/godot/india-temple.png) |

## เทศกาลจีน

[ตัวอย่าง PNG ฟรี](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/china-festival-pixel-ui-free-sample.zip) · [ชุดเต็ม · $3.00 ช่วง winter บน itch.io](https://dlate-1201.itch.io/china-festival-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=china-festival-pixel-ui)

ติดตั้งไว้ที่ `res://china_ui/`

| **Ink Wash** · `inkwash.tres` | **Jade** · `jade.tres` |
|:--|:--|
| [![Ink Wash ใน Godot](previews/compare/godot/china-inkwash.png)](previews/compare/godot/china-inkwash.png) | [![Jade ใน Godot](previews/compare/godot/china-jade.png)](previews/compare/godot/china-jade.png) |

| **Lacquer** · `lacquer.tres` | **Porcelain** · `porcelain.tres` |
|:--|:--|
| [![Lacquer ใน Godot](previews/compare/godot/china-lacquer.png)](previews/compare/godot/china-lacquer.png) | [![Porcelain ใน Godot](previews/compare/godot/china-porcelain.png)](previews/compare/godot/china-porcelain.png) |

## Wafu Teahouse

[ตัวอย่าง PNG ฟรี](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/wafu-teahouse-ui-free-sample.zip) · [Full pack · $3.00 ช่วง winter บน itch.io](https://dlate-1201.itch.io/wafu-teahouse-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=wafu-teahouse-ui) · [¥500 บน BOOTH](https://booth.pm/ja/items/9376337)

ติดตั้งไว้ที่ `res://wafu_ui/`

| **Ai** · `ai.tres` | **Sakura** · `sakura.tres` |
|:--|:--|
| [![Ai ใน Godot](previews/compare/godot/wafu-ai.png)](previews/compare/godot/wafu-ai.png) | [![Sakura ใน Godot](previews/compare/godot/wafu-sakura.png)](previews/compare/godot/wafu-sakura.png) |

| **Shu** · `shu.tres` | **Sumi** · `sumi.tres` |
|:--|:--|
| [![Shu ใน Godot](previews/compare/godot/wafu-shu.png)](previews/compare/godot/wafu-shu.png) | [![Sumi ใน Godot](previews/compare/godot/wafu-sumi.png)](previews/compare/godot/wafu-sumi.png) |

## ตลาดกลางคืนไทย

[ตัวอย่าง PNG ฟรี](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/thai-night-market-ui-free-sample.zip) · [ชุดเต็ม · $6 บน Gumroad](https://reseorchai.gumroad.com/l/thai-night-market-ui?utm_source=github&utm_medium=godot&utm_campaign=thai_night_market&utm_content=thai-night-market-ui)

ติดตั้งไว้ที่ `res://thai_ui/`

| **Floating Market** · `floating_market.tres` | **Jasmine Leaf** · `jasmine_leaf.tres` |
|:--|:--|
| [![Floating Market ใน Godot](previews/compare/godot/thai-floating_market.png)](previews/compare/godot/thai-floating_market.png) | [![Jasmine Leaf ใน Godot](previews/compare/godot/thai-jasmine_leaf.png)](previews/compare/godot/thai-jasmine_leaf.png) |

| **Night Market** · `night_market.tres` | **Songkran** · `songkran.tres` |
|:--|:--|
| [![Night Market ใน Godot](previews/compare/godot/thai-night_market.png)](previews/compare/godot/thai-night_market.png) | [![Songkran ใน Godot](previews/compare/godot/thai-songkran.png)](previews/compare/godot/thai-songkran.png) |

## ตลาดกลางคืนอินโดนีเซีย

[<img src="previews/runtime/Pip-four-palettes.gif" width="315" alt="ภายใต้สายโคมไฟ มีเต่าโบกมืออยู่ข้างไม้เสียบสะเต๊ะ เคอร์เซอร์เลื่อนผ่านเค้กไปที่พัสดุสีเขียว ร้านเปลี่ยนสีจากน้ำเงิน เป็นสีเขียวอมฟ้า สีเขียว และสีแดง Pip กัดหนึ่งคำ มีหัวใจเด้งขึ้นมาแล้ว Pip ก็กระโดด">](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/previews/runtime/Pip-four-palettes.mp4)

**Pip กำลังกินขนม** · [ดูทั้ง 4 พาเลทใน 4 วินาที](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/previews/runtime/Pip-four-palettes.mp4)

สร้างขึ้นใน Godot โดยใช้ Art และ Theme จากแพ็กแบบเสียเงิน (ผู้ใช้ต้องเขียนระบบร้านค้าเอง)

[ตัวอย่าง PNG ฟรี](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/indonesia-pasar-malam-ui-free-sample.zip) · [แพ็กเต็ม · $3.00 ช่วง Winter บน itch.io](https://dlate-1201.itch.io/indonesia-pasar-malam-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=indonesia-pasar-malam-ui)

ติดตั้งไว้ที่ `res://indo_ui/`

| **Pantai** · `pantai.tres` | **Pasar Malam** · `pasar_malam.tres` |
|:--|:--|
| [![Pantai ใน Godot](previews/compare/godot/indonesia-pantai.png)](previews/compare/godot/indonesia-pantai.png) | [![Pasar Malam ใน Godot](previews/compare/godot/indonesia-pasar_malam.png)](previews/compare/godot/indonesia-pasar_malam.png) |

| **Rempah** · `rempah.tres` | **Sawah** · `sawah.tres` |
|:--|:--|
| [![Rempah ใน Godot](previews/compare/godot/indonesia-rempah.png)](previews/compare/godot/indonesia-rempah.png) | [![Sawah ใน Godot](previews/compare/godot/indonesia-sawah.png)](previews/compare/godot/indonesia-sawah.png) |

## Día de Muertos

[ตัวอย่าง PNG ฟรี](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/dia-de-muertos-pixel-ui-free-sample.zip) · [ชุดเต็ม · $6 บน Gumroad](https://reseorchai.gumroad.com/l/dia-de-muertos-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=dia_de_muertos&utm_content=dia-de-muertos-pixel-ui)

ติดตั้งไว้ที่ `res://muertos_ui/`

| **Cempasúchil** · `cempasuchil.tres` | **Papel** · `papel.tres` |
|:--|:--|
| [![Cempasúchil ใน Godot](previews/compare/godot/muertos-cempasuchil.png)](previews/compare/godot/muertos-cempasuchil.png) | [![Papel ใน Godot](previews/compare/godot/muertos-papel.png)](previews/compare/godot/muertos-papel.png) |

| **Plata** · `plata.tres` | **Vela** · `vela.tres` |
|:--|:--|
| [![Plata ใน Godot](previews/compare/godot/muertos-plata.png)](previews/compare/godot/muertos-plata.png) | [![Vela ใน Godot](previews/compare/godot/muertos-vela.png)](previews/compare/godot/muertos-vela.png) |

[World Pixel UI Bundle · USD 9](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=world-pixel-ui-bundle) · [Gumroad](https://reseorchai.gumroad.com/l/world-pixel-ui-bundle?utm_source=github&utm_medium=readme&utm_campaign=world_pixel_ui) · [ดูตัวอย่างมาสคอตและ Inventory แบบเคลื่อนไหว](README.md#world-pixel-ui-bundle) · [ตัวอย่างฟรีและ License](README.md#files-and-licence) · [รายการไฟล์](compare.json)

ตารางเปรียบเทียบแสดงข้อมูลของเวอร์ชันเสียเงิน แต่ละแพ็คจะมี License แยกกัน สำหรับแพ็ค India, China และ Día de Muertos จะมีข้อกำหนดเพิ่มเติมเกี่ยวกับการใช้งานอย่างเหมาะสม ส่วนใน Guide จะมีเพียงภาพตัวอย่างเท่านั้น
