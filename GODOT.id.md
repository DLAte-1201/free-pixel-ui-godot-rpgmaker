# Godot · Amber CRT

▶ [**World Pixel UI Kit: Coba demo di browser**](https://reseorch-ai.com/pixel-ui-kit/?utm_source=github&utm_medium=godot&utm_campaign=ui_kit) (Godot 4) · [Gumroad](https://reseorchai.gumroad.com/l/world-pixel-ui-kit?utm_source=github&utm_medium=godot&utm_campaign=ui_kit)

[<img src="showcase/seo-gyeongmin.png" width="64" height="64" alt="Seo Gyeongmin">](https://www.youtube.com/watch?v=vmly34p7kMA&t=42s) **Seo Gyeongmin (서경민)** · [ReSeorch.AI](https://reseorch-ai.com/en/) · Hardcoal Games

Harga Winter di itch.io berakhir pada 5 Januari 2027 pukul 15:00 UTC. Paket tunggal akan kembali ke $6.

![Tombol Godot berubah saat hover dan ditekan. Checkbox Music dan Subtitles dapat dinyalakan dan dimatikan.](previews/runtime/amber-controls.gif)

[**Download ZIP gratis**](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.1.0/amber-godot-project.zip) · [Sumber](samples/retro-pixel-ui-godot) · [Gambar](previews/runtime/amber.png)

Ekstrak, impor `project.godot` ke Godot 4.3+ dan tekan **F5**. Coba centang **Subtitles** di menu sampel.

Sedang membuat inventaris? [Edit hotbar retro di browser](https://agents.reseorch-ai.com/pixel-hotbar#89,91,93,96,97,100) dan ekspor scene secara gratis, atau [coba empat hotbar siap pakai](HOTBAR.id.md).

## Lewati kontrol yang dinonaktifkan dengan Tab di Godot 4

Coba ini pada salinan [adegan demo Amber](samples/retro-pixel-ui-godot/addons/retro_pixel_ui_free/demo.tscn). Kedua kontrol yang redup masih menerima fokus keyboard pada sampel aslinya. Anda bisa melompatinya tanpa mengubah artwork.

1. Di bawah `Margin/Root/Controls`, pilih `Buttons/Disabled` dan `Checks/CheckDisabled`.
2. Di Inspector, atur **Focus → Mode** ke **None** pada keduanya. Biarkan kontrol lainnya tetap seperti semula. [Mode fokus Godot](https://docs.godotengine.org/en/stable/classes/class_control.html#enum-control-focusmode) menentukan kontrol mana yang bisa menerima fokus.
3. Jalankan scene, beri fokus pada **Button**, lalu tekan Tab empat kali. Urutannya: **Toggled → Music → Subtitles → Button**. Shift+Tab seharusnya mengembalikan fokus ke **Subtitles**. Tekan Enter untuk mengubah statusnya.

Kami telah menguji urutan fokus ini di Godot 4.7.2. GIF di atas menunjukkan kontrol mouse aslinya. Proyek gratis ini mencakup semua yang diperlukan untuk latihan ini.

Untuk tiga palet warna tambahan, lihat [Retro Pixel UI](https://dlate-1201.itch.io/retro-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=amber_keyboard_1220&utm_content=retro-pixel-ui). Untuk seluruh delapan paket dan bonus Korea, lihat [World Pixel UI Bundle](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=godot&utm_campaign=amber_keyboard_1220&utm_content=world-pixel-ui-bundle).

## Gunakan di game Anda

Salin `addons/retro_pixel_ui_free` ke folder `addons` proyek Anda. Atur **Theme** pada Control induk ke `amber.tres` dan **Texture Filter** ke **Nearest**. Button, CheckBox, dan Label akan mewarisi tema tersebut. Gunakan latar belakang gelap.

Proyek gratis ini mencakup Galmuri11, 16 ikon, dan dua kursor. [Penggunaan game komersial diizinkan](samples/retro-pixel-ui-godot/addons/retro_pixel_ui_free/LICENSE.txt). Sertakan [lisensi font](samples/retro-pixel-ui-godot/addons/retro_pixel_ui_free/fonts/OFL.txt) bersama font tersebut. Karya seni gratis ini berada di bawah [CC BY 4.0](LICENSE.md). Gunakan, ubah, dan bagikan, termasuk untuk tujuan komersial, dengan kredit berikut: "Pixel UI by Gyeongmin Seo (Hardcoal Games), CC BY 4.0".

Kami merekam klik berbasis skrip di Godot 4.7.2. Unduhan ini tidak memerlukan skrip atau plugin. [Cara kami menggunakan AI untuk membuat pack ini](samples/retro-pixel-ui-godot/addons/retro_pixel_ui_free/README.txt)

## 34 tema Godot

[Retro Pixel UI · $3.00 winter](https://dlate-1201.itch.io/retro-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=retro-pixel-ui) menambahkan Fantasy, Green Terminal, dan Ice LCD ke Amber. [Bandingkan keempatnya](#retro-pixel-ui).

[World Pixel UI Bundle · USD 9](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=bundle). Termasuk seluruh delapan paket plus Hanji dan Dancheong.

[Bundle di Gumroad](https://reseorchai.gumroad.com/l/world-pixel-ui-bundle?utm_source=github&utm_medium=demo&utm_campaign=amber_crt&utm_content=bundle) · [Lihat animasi maskot dan inventaris](README.md#world-pixel-ui-bundle)

Tema berbayar di bawah ini menggunakan menu 240 × 112 yang sama di Godot 4.7.2. Setiap tema menyertakan latar belakang Panel sendiri. Kontrol yang redup dinonaktifkan.

Untuk tema berbayar, salin seluruh foldernya dari `godot/` ke root proyek Anda. Gunakan Panel di belakang kontrol agar teks tetap terbaca jelas pada palet warna terang.

[Tombol dan kursor](PARTS.id.md) · [Bandingkan harga](README.md#compare-prices) · [Skin RPG Maker](RPG-MAKER.id.md) · [Semua sampel](README.md)

[Retro Pixel UI](#retro-pixel-ui) · [Korean Dancheong](#korean-dancheong) · [Age of Sail](#age-of-sail) · [India Festival](#india-festival) · [China Festival](#china-festival) · [Wafu Teahouse](#wafu-teahouse) · [Thai Night Market](#thai-night-market) · [Indonesia Pasar Malam](#indonesia-pasar-malam) · [Día de Muertos](#día-de-muertos)

## Retro Pixel UI

[Demo Amber gratis](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.1.0/amber-godot-project.zip) · [Paket lengkap · $3.00 promo winter di itch.io](https://dlate-1201.itch.io/retro-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=retro-pixel-ui)

Instal di `res://retro_ui/`.

| **Amber CRT** · `amber.tres` | **Fantasy** · `fantasy.tres` |
|:--|:--|
| [![Amber CRT di Godot](previews/compare/godot/retro-amber.png)](previews/compare/godot/retro-amber.png) | [![Fantasy di Godot](previews/compare/godot/retro-fantasy.png)](previews/compare/godot/retro-fantasy.png) |

| **Green Terminal** · `green.tres` | **Ice LCD** · `ice.tres` |
|:--|:--|
| [![Green Terminal di Godot](previews/compare/godot/retro-green.png)](previews/compare/godot/retro-green.png) | [![Ice LCD di Godot](previews/compare/godot/retro-ice.png)](previews/compare/godot/retro-ice.png) |

## Korean Dancheong

Eksklusif bundle · [World Pixel UI Bundle · USD 9](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=world-pixel-ui-bundle) · [Gumroad](https://reseorchai.gumroad.com/l/world-pixel-ui-bundle?utm_source=github&utm_medium=readme&utm_campaign=world_pixel_ui) · [Lihat animasi maskot dan inventaris](README.md#world-pixel-ui-bundle)

Instal di `res://korea_bonus/`.

| **Dancheong** · dancheong.tres | **Hanji** · hanji.tres |
|:--|:--|
| [![Dancheong di Godot](previews/compare/godot/korea-dancheong.png)](previews/compare/godot/korea-dancheong.png) | [![Hanji di Godot](previews/compare/godot/korea-hanji.png)](previews/compare/godot/korea-hanji.png) |

## Era Layar

[Sampel PNG gratis](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/age-of-sail-pixel-ui-free-sample.zip) · [Paket lengkap · $3.00 promo winter di itch.io](https://dlate-1201.itch.io/age-of-sail-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=age-of-sail-pixel-ui)

Instal di `res://sail_ui/`.

| **Brass** · `brass.tres` | **Chart** · `chart.tres` |
|:--|:--|
| [![Brass di Godot](previews/compare/godot/sail-brass.png)](previews/compare/godot/sail-brass.png) | [![Chart di Godot](previews/compare/godot/sail-chart.png)](previews/compare/godot/sail-chart.png) |

| **Storm** · `storm.tres` | **Tropic** · `tropic.tres` |
|:--|:--|
| [![Storm di Godot](previews/compare/godot/sail-storm.png)](previews/compare/godot/sail-storm.png) | [![Tropic di Godot](previews/compare/godot/sail-tropic.png)](previews/compare/godot/sail-tropic.png) |

## Festival India

[Sampel PNG gratis](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/india-festival-pixel-ui-free-sample.zip) · [Paket lengkap · $3.00 winter di itch.io](https://dlate-1201.itch.io/india-festival-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=india-festival-pixel-ui)

Instal di dalam `res://india_ui/`.

| **Ganesh Chaturthi** · `chaturthi.tres` | **Diwali** · `diwali.tres` |
|:--|:--|
| [![Ganesh Chaturthi di Godot](previews/compare/godot/india-chaturthi.png)](previews/compare/godot/india-chaturthi.png) | [![Diwali di Godot](previews/compare/godot/india-diwali.png)](previews/compare/godot/india-diwali.png) |

| **Holi** · `holi.tres` | **Temple** · `temple.tres` |
|:--|:--|
| [![Holi di Godot](previews/compare/godot/india-holi.png)](previews/compare/godot/india-holi.png) | [![Temple di Godot](previews/compare/godot/india-temple.png)](previews/compare/godot/india-temple.png) |

## Festival China

[Sampel PNG gratis](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/china-festival-pixel-ui-free-sample.zip) · [Paket lengkap · $3.00 winter di itch.io](https://dlate-1201.itch.io/china-festival-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=china-festival-pixel-ui)

Instal di `res://china_ui/`.

| **Ink Wash** · `inkwash.tres` | **Jade** · `jade.tres` |
|:--|:--|
| [![Ink Wash di Godot](previews/compare/godot/china-inkwash.png)](previews/compare/godot/china-inkwash.png) | [![Jade di Godot](previews/compare/godot/china-jade.png)](previews/compare/godot/china-jade.png) |

| **Lacquer** · `lacquer.tres` | **Porcelain** · `porcelain.tres` |
|:--|:--|
| [![Lacquer di Godot](previews/compare/godot/china-lacquer.png)](previews/compare/godot/china-lacquer.png) | [![Porcelain di Godot](previews/compare/godot/china-porcelain.png)](previews/compare/godot/china-porcelain.png) |

## Wafu Teahouse

[Sampel PNG gratis](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/wafu-teahouse-ui-free-sample.zip) · [Paket lengkap · $3.00 winter di itch.io](https://dlate-1201.itch.io/wafu-teahouse-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=wafu-teahouse-ui) · [¥500 di BOOTH](https://booth.pm/ja/items/9376337)

Instal di `res://wafu_ui/`.

| **Ai** · `ai.tres` | **Sakura** · `sakura.tres` |
|:--|:--|
| [![Ai di Godot](previews/compare/godot/wafu-ai.png)](previews/compare/godot/wafu-ai.png) | [![Sakura di Godot](previews/compare/godot/wafu-sakura.png)](previews/compare/godot/wafu-sakura.png) |

| **Shu** · `shu.tres` | **Sumi** · `sumi.tres` |
|:--|:--|
| [![Shu di Godot](previews/compare/godot/wafu-shu.png)](previews/compare/godot/wafu-shu.png) | [![Sumi di Godot](previews/compare/godot/wafu-sumi.png)](previews/compare/godot/wafu-sumi.png) |

## Thai Night Market

[Sampel PNG gratis](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/thai-night-market-ui-free-sample.zip) · [Paket lengkap · $6 di Gumroad](https://reseorchai.gumroad.com/l/thai-night-market-ui?utm_source=github&utm_medium=godot&utm_campaign=thai_night_market&utm_content=thai-night-market-ui)

Instal di `res://thai_ui/`.

| **Floating Market** · `floating_market.tres` | **Jasmine Leaf** · `jasmine_leaf.tres` |
|:--|:--|
| [![Floating Market di Godot](previews/compare/godot/thai-floating_market.png)](previews/compare/godot/thai-floating_market.png) | [![Jasmine Leaf di Godot](previews/compare/godot/thai-jasmine_leaf.png)](previews/compare/godot/thai-jasmine_leaf.png) |

| **Night Market** · `night_market.tres` | **Songkran** · `songkran.tres` |
|:--|:--|
| [![Night Market di Godot](previews/compare/godot/thai-night_market.png)](previews/compare/godot/thai-night_market.png) | [![Songkran di Godot](previews/compare/godot/thai-songkran.png)](previews/compare/godot/thai-songkran.png) |

## Pasar Malam Indonesia

[<img src="previews/runtime/Pip-four-palettes.gif" width="315" alt="Di bawah deretan lampion, seekor kura-kura melambai di samping tusuk sate. Kursor berpindah ke kue lalu ke paket hijau. Warna toko berubah dari biru ke teal, hijau, lalu merah. Pip menggigit sesuatu, muncul ikon hati, dan Pip melompat.">](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/previews/runtime/Pip-four-palettes.mp4)

**Pip memilih camilan** · [Tonton keempat palet dalam 4 detik](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/previews/runtime/Pip-four-palettes.mp4)

Disusun di Godot menggunakan aset dan tema dari paket berbayar. Implementasikan logika toko Anda sendiri.

[Sampel PNG gratis](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/indonesia-pasar-malam-ui-free-sample.zip) · [Paket lengkap · $3.00 promo winter di itch.io](https://dlate-1201.itch.io/indonesia-pasar-malam-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=indonesia-pasar-malam-ui)

Instal di `res://indo_ui/`.

| **Pantai** · `pantai.tres` | **Pasar Malam** · `pasar_malam.tres` |
|:--|:--|
| [![Pantai di Godot](previews/compare/godot/indonesia-pantai.png)](previews/compare/godot/indonesia-pantai.png) | [![Pasar Malam di Godot](previews/compare/godot/indonesia-pasar_malam.png)](previews/compare/godot/indonesia-pasar_malam.png) |

| **Rempah** · `rempah.tres` | **Sawah** · `sawah.tres` |
|:--|:--|
| [![Rempah di Godot](previews/compare/godot/indonesia-rempah.png)](previews/compare/godot/indonesia-rempah.png) | [![Sawah di Godot](previews/compare/godot/indonesia-sawah.png)](previews/compare/godot/indonesia-sawah.png) |

## Día de Muertos

[Sampel PNG gratis](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/dia-de-muertos-pixel-ui-free-sample.zip) · [Paket lengkap · $6 di Gumroad](https://reseorchai.gumroad.com/l/dia-de-muertos-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=dia_de_muertos&utm_content=dia-de-muertos-pixel-ui)

Instal di `res://muertos_ui/`.

| **Cempasúchil** · `cempasuchil.tres` | **Papel** · `papel.tres` |
|:--|:--|
| [![Cempasúchil di Godot](previews/compare/godot/muertos-cempasuchil.png)](previews/compare/godot/muertos-cempasuchil.png) | [![Papel di Godot](previews/compare/godot/muertos-papel.png)](previews/compare/godot/muertos-papel.png) |

| **Plata** · `plata.tres` | **Vela** · `vela.tres` |
|:--|:--|
| [![Plata di Godot](previews/compare/godot/muertos-plata.png)](previews/compare/godot/muertos-plata.png) | [![Vela di Godot](previews/compare/godot/muertos-vela.png)](previews/compare/godot/muertos-vela.png) |

[World Pixel UI Bundle · USD 9](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=world-pixel-ui-bundle) · [Gumroad](https://reseorchai.gumroad.com/l/world-pixel-ui-bundle?utm_source=github&utm_medium=readme&utm_campaign=world_pixel_ui) · [Lihat animasi maskot dan inventaris](README.md#world-pixel-ui-bundle) · [Sampel gratis dan lisensi](README.md#files-and-licence) · [Indeks file](compare.json)

Tabel perbandingan menampilkan edisi berbayar. Setiap paket memiliki lisensi tersendiri. India, China, dan Día de Muertos menyertakan ketentuan penggunaan tambahan untuk menjaga rasa hormat. Panduan hanya berisi pratinjau.
