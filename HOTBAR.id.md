# Hotbar piksel gratis untuk Godot 4

[English](HOTBAR.md) · [Deutsch](HOTBAR.de.md) · [Español](HOTBAR.es.md) · Bahasa Indonesia · [日本語](HOTBAR.ja.md) · [Português (Brasil)](HOTBAR.pt-BR.md) · [ไทย](HOTBAR.th.md) · [简体中文](HOTBAR.zh-Hans.md)

[![Enam slot inventaris di Godot. Pilihan berpindah melintasi perbekalan kapal, pasar malam Thailand, kedai teh Jepang, dan menu retro.](previews/runtime/godot-hotbars.gif)](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/pixel-hotbars-godot.zip)

**[Unduh empat adegan Godot](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/pixel-hotbars-godot.zip)** · [Edit bar secara online](https://agents.reseorch-ai.com/pixel-hotbar) · [Pemilih offline](#make-your-own-bar) · [Lihat semua 100](ICONS.id.md)

Ekstrak proyek, impor `project.godot`, lalu tekan **F5**. Klik slot, berpindah dengan tombol panah, lalu tekan Space atau Enter. Bingkai emas menandai pilihan Anda. Game Anda yang menentukan fungsi item yang dipilih.

## Gunakan di game Anda

Salin folder dari `ui/panels/` ke dalam proyek Godot Anda. Buka `Hotbar.tscn` atau tambahkan sebagai child dari Control. Setiap bar enam slot berukuran 464 × 86 piksel. Pastikan folder `icons` tetap berada di sebelahnya. Setiap slot adalah Button bawaan. Hubungkan sinyal `pressed` ke logika item Anda sendiri.

| Folder | Enam ikon gratis | Paket lengkap opsional |
|---|---|---|
| sail · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#23,14,17,15,22,24) | Kapal layar tinggi, kompas, peta laut, burung beo, teropong, peti harta karun | [Age of Sail](https://dlate-1201.itch.io/age-of-sail-pixel-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |
| thai · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#48,42,40,43,37,47) | Tuk-tuk, ketan mangga, gajah, keranjang, mi perahu, es teh | [Thai Night Market](https://reseorchai.gumroad.com/l/thai-night-market-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |
| wafu · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#8,2,5,6,12,3) | Lentera kertas, bento, koi, kucing keberuntungan, teko, dango | [Wafu Teahouse](https://dlate-1201.itch.io/wafu-teahouse-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |
| retro · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#89,91,93,96,97,100) | Tas, buku, obrolan, jam, koin, bendera | [Retro Pixel UI](https://dlate-1201.itch.io/retro-pixel-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |

Proyek contoh ini berjalan tanpa plugin atau skrip. Kami merekam 24 pilihan di Godot 4.7.2 dan mengatur durasi loop untuk halaman ini.

<a id="make-your-own-bar"></a>

## Buat bar Anda sendiri

[Buat hotbar di browser Anda](https://agents.reseorch-ai.com/pixel-hotbar). Pilih slot, ketuk ikon, lalu ekspor ZIP. Salin folder PixelHotbar ke dalam proyek Godot 4.3+ Anda. Folder tersebut berisi adegan, PNG yang Anda pilih, dan lisensinya. Browser membuat file langsung di perangkat Anda. Tidak perlu masuk atau mengunggah.

**[Dapatkan pemilih offline](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/pixel-ui-icons.zip)** beserta 100 PNG gratis asli dan lisensinya. Ekstrak, buka folder `pixel-ui-icons`, lalu jalankan perintah ini dengan Python 3.10 atau lebih baru. Tidak perlu paket Python, akun game, atau layanan online.

```sh
python scripts/pick.py --list
python scripts/pick.py --theme sail "tall ship" compass "sea chart" parrot spyglass "treasure chest" --godot --out harbor
```

Perintah kedua membuat bar yang ditampilkan pertama dalam klip. Gunakan satu hingga delapan slot. Folder tujuan harus baru. Hapus `--godot` untuk mengekspor PNG, lisensi, dan indeks JSON saja. Setiap PNG asli tetap mempertahankan resolusi 16 × 16 atau 32 × 32.

Untuk **RPG Maker MV dan MZ**, baca `sheet_id` di `selection.json`. Bar harbor menggunakan ID **23, 14, 17, 15, 22, 24** pada [lembar gratis](ICONSET.id.md) kami. Gunakan ID baru jika Anda menambahkannya ke lembar lain.

## Apakah paket ini memiliki paus?

```sh
python scripts/pick.py --theme sail --show-packs whale
```

Paus adalah salah satu dari 48 ikon dalam [paket Age of Sail (harga normal US$6)](https://dlate-1201.itch.io/age-of-sail-pixel-ui?utm_source=github&utm_medium=example&utm_campaign=pixel_hotbars). 12 ikon bahari gratis mencakup kapal dan burung beo. Paket lengkapnya juga ada di Bagian 2 dari [World Pixel UI Bundle](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=example&utm_campaign=pixel_hotbars) sebagai file 07. Cukup beli sekali saja.

Sudah memiliki paket ini? Sertakan ZIP asli Anda secara lokal. Ganti jalurnya dalam perintah ini.

```sh
python scripts/pick.py --theme sail compass whale parrot --owned "age-of-sail-pixel-ui-4-palettes.zip" --godot --out wharf
```

Pemilih mengenali paket satuan asli, bundel lengkap, serta dua bagian ZIP-nya melalui checksum. Ulangi `--owned` untuk beberapa file. Arsip yang lebih baru atau dikemas ulang mungkin tidak dikenali. File gratis diprioritaskan. Untuk pilihan tambahan, pemilih menggunakan satu palet per paket. Unduhan publik tidak berisi ikon berbayar.

## Gunakan dengan asisten

[Agent Skill](skills/pixel-ui-icons/SKILL.md) menggunakan pemilih offline yang sama. Dari folder proyek Anda, gunakan [skills CLI](https://skills.sh/docs) untuk mengambil pemilih, 100 ikon, dan lisensinya dalam satu arsip 97 KB.

```sh
npx skills add https://agents.reseorch-ai.com --skill pixel-ui-icons
```

[Periksa digest arsip](https://agents.reseorch-ai.com/.well-known/agent-skills/index.json) · [Bandingkan empat inventaris](showcase/README.md)

Untuk instalasi GitHub, gunakan `npx skills add DLAte-1201/free-pixel-ui-godot-rpgmaker --skill pixel-ui-icons`. Kedua sumber menyediakan file yang sama.

> Use $pixel-ui-icons to make a six-slot Godot hotbar with a tall ship, compass, sea chart, parrot, spyglass and treasure chest. Use free nautical art, keep this order and put the result in a new folder.

Pemilih tidak mengirim nama file atau pencarian Anda ke mana pun. Instalasi melalui CLI menggunakan jaringan. Tautan toko opsional menyertakan tag kampanye.

ReSeorch.AI menjual paket lengkapnya. Kami membuat adegan, alat, dan karya seni dengan bantuan AI. Karya seni gratis ini berada di bawah [CC BY 4.0](LICENSE.md). Gunakan, ubah, dan bagikan, termasuk untuk tujuan komersial, dengan kredit berikut: "Pixel UI by Gyeongmin Seo (Hardcoal Games), CC BY 4.0". Pemberitahuan asli di setiap folder mencakup karya seni tersebut.
