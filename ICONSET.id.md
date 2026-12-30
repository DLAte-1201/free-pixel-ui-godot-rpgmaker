# 100 ikon gratis untuk RPG Maker MV dan MZ

[English](ICONSET.md) · [Deutsch](ICONSET.de.md) · [Español](ICONSET.es.md) · Bahasa Indonesia · [日本語](ICONSET.ja.md) · [Português (Brasil)](ICONSET.pt-BR.md) · [ไทย](ICONSET.th.md) · [简体中文](ICONSET.zh-Hans.md)

[<img src="showcase/seo-gyeongmin.png" width="64" height="64" alt="Seo Gyeongmin">](https://www.youtube.com/watch?v=vmly34p7kMA&t=42s) **Seo Gyeongmin (서경민)** · [ReSeorch.AI](https://reseorch-ai.com/en/) · Hardcoal Games

**Butuh menu yang serasi?** [Bandingkan palet gratis dan berbayar](README.md#world-pixel-ui-bundle) atau [lihat paket lengkap satuan](ICONS.id.md).

[![Tonton empat menu inventaris aktif dengan ikon, bingkai, dan maskot berbeda](showcase/World-Pixel-UI.gif)](showcase/README.md)

[**Unduh semua 100 ikon dalam satu ZIP ↓**](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.2.0/100-free-rpg-maker-icons.zip) · [Tujuh skin jendela gratis](RPG-MAKER.id.md) · [Lihat semua sampel](README.md)

ZIP ini berisi `IconSet.png`, indeks CSV, dan lisensi untuk delapan sampel gratis. Slot pertama kosong. ID 1–100 masing-masing berisi ikon berbeda. Karya seni gratis ini berada di bawah [CC BY 4.0](LICENSE.md). Gunakan, ubah, dan bagikan, termasuk untuk tujuan komersial, dengan kredit berikut: "Pixel UI by Gyeongmin Seo (Hardcoal Games), CC BY 4.0".

## Temukan satu gambar

[Cari berdasarkan nama atau ID lembar](https://agents.reseorch-ai.com/pixel-hotbar#23,14,17,15,22,24) di browser Anda. Coba `23` untuk kapal layar tinggi. **Export Godot scene** menyertakan PNG pilihan beserta lisensinya. [Pemilih offline](HOTBAR.id.md#make-your-own-bar)

[**Pilih satu dari 100 PNG berdasarkan gambar**](ICONS.id.md) dan simpan dalam ukuran aslinya.

[**Lihat semua 100 ikon beserta nomornya**](pixel-icon-guide.pdf) · [Unduh PDF satu halaman](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/pixel-icon-guide.pdf)

Buka PDF di pembaca lalu pilih gambar untuk mengunduh PNG aslinya. Aset asli India dan retro berukuran 16 × 16. Enam set lainnya berukuran 32 × 32. Setiap baris menaut ke lisensi untuk set tersebut.

Untuk hasil JSON, cari berdasarkan [food](https://agents.reseorch-ai.com/api/products?q=food%20icons&max_usd=0), [Mexican sugar skull](https://agents.reseorch-ai.com/api/products?q=Mexican%20sugar%20skull&max_usd=0), atau [icon 32](https://agents.reseorch-ai.com/api/products?q=icon%2032&max_usd=0). Setiap hasil di `icon_matches` berisi URL PNG asli, ukuran file, checksum, lisensi, dan ID lembar mandiri.

## Gunakan lembar ikon

**Memulai dengan database kosong?** Cadangkan `img/system/IconSet.png`, letakkan lembar baru di sana, lalu mulai ulang uji main. Anda dapat menggunakan lembar siap pakai tanpa memasang apa pun.

**Sudah menggunakan ikon?** Pertahankan lembar yang ada. Simpan [alat Python](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/join_icons.py) di sebelah ZIP. Gunakan Python 3.10 atau lebih baru. Ubah jalur pertama agar mengarah ke game Anda.

```sh
python -m pip install "Pillow>=9.1"
python join_icons.py --base "My Game/img/system/IconSet.png" 100-free-rpg-maker-icons.zip --out merged
```

## Tambahkan ikon tanpa mengubah ID yang ada

[Unduh alat Python](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/join_icons.py) · [Baca kode sumber](join_icons.py)

Pertahankan gambar yang sudah ditetapkan ke item Anda. Alat ini membaca `IconSet.png` Anda saat ini, menambahkan baris di bawahnya, dan membuat **folder baru** berisi lembar gabungan serta peta ID. Berjalan secara lokal. Proyek Anda tetap tidak tersentuh.

## Coba 12 ikon secara gratis

Simpan [Wafu Teahouse](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/wafu-teahouse-ui-free-sample.zip) dan `join_icons.py` di folder yang sama. Buka terminal di sana. Gunakan Python 3.10 atau lebih baru.

```sh
python -m pip install "Pillow>=9.1"
python join_icons.py --new wafu-teahouse-ui-free-sample.zip --out teahouse
```

Buka `teahouse/IconSet.png`. Slot 0 tetap kosong dan ID 1–12 berisi ikon. Gunakan `--new` untuk uji coba atau game kosong. Untuk proyek yang sudah ada, mulai dengan `--base`.

## Pertahankan ikon game Anda

Ubah jalur pertama ke lembar proyek Anda. Tambahkan sebanyak mungkin paket satuan sesuai kebutuhan, sesuai urutan yang Anda inginkan.

```sh
python join_icons.py --base "My Game/img/system/IconSet.png" wafu-teahouse-ui-free-sample.zip age-of-sail-pixel-ui-free-sample.zip --out combined
```

Jika lembar asli Anda memiliki 20 baris, ID 0–319 mempertahankan gambarnya. Kedua sampel menambahkan ID 320–343.

1. Periksa `combined/ids.csv` untuk nomor sumber, nama file, dan ID baru. Untuk sebuah lembar, ID lama adalah posisi pada lembar masuk tersebut.
2. Cadangkan lembar yang ada di luar proyek Anda. Uji `IconSet.png` baru di dalam salinan folder `img/system` game.
3. Mulai ulang uji main. Periksa item yang familiar, lalu tetapkan salah satu ID baru ke item uji.

### Enam ZIP gratis berisi masing-masing 12 ikon

[Wafu Teahouse](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/wafu-teahouse-ui-free-sample.zip) · [Age of Sail](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/age-of-sail-pixel-ui-free-sample.zip) · [China Festival](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/china-festival-pixel-ui-free-sample.zip) · [Thai Night Market](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/thai-night-market-ui-free-sample.zip) · [Pasar Malam](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/indonesia-pasar-malam-ui-free-sample.zip) · [Día de Muertos](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/dia-de-muertos-pixel-ui-free-sample.zip)

### Menggunakan lembar lengkap

[Retro Pixel Icon Set · $2](https://reseorchai.gumroad.com/l/maker-iconset-48?utm_source=github&utm_medium=guide&utm_campaign=iconset) berisi 48 desain dalam Fantasy dan Amber. Gunakan ZIP-nya untuk Fantasy atau masukkan `IconSet_amber.png` hasil ekstrak untuk Amber. Anda juga dapat memasukkan keduanya sekaligus.

Set yang sama tersedia di [BOOTH seharga ¥250](https://booth.pm/ja/items/9376250). ID gratis 85–100 cocok persis dengan 16 ikon Amber dalam urutan berbeda. Jika Anda hanya memerlukan 16 ikon tersebut, lembar gratis sudah menyediakannya. Periksa ID slot sebelum mengganti lembar yang ada.

```sh
python join_icons.py --base "My Game/img/system/IconSet.png" maker-iconset-48.zip --out retro
```

Lembar lengkap mempertahankan padding-nya. Pada basis 20 baris, desain pertama berada di 321 karena lembar masuk memiliki slot 0 kosong. Gunakan peta untuk melihat lokasi setiap ikon yang terlihat.

#### ID lembar mandiri untuk 16 ikon bersama

Free sheet ID adalah slot pada `IconSet.png` gratis. Amber ID adalah slot pada `IconSet_amber.png` mandiri. Keduanya bukan ID setelah `join_icons.py` menambahkan baris.

| Free sheet ID | Amber ID | Icon |
|---|---|---|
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
## Format file dan otomatisasi

- Lembar standar selebar 512px dengan 16 kolom kotak 32px. Alat ini membatasi tinggi output hingga 8192px. Kisi khusus memerlukan tata letak berbeda.
- Setiap ZIP menggunakan satu `IconSet.png` atau, jika tidak ada, PNG di dalam `sprites/icons/`. Ekstrak bundel luar terlebih dahulu. Pilih satu PNG langsung jika ZIP berisi beberapa lembar.
- Untuk ikon satuan, masukkan folder berisi PNG 32×32 atau 16×16. File dimuat berdasarkan urutan nama. Ikon kecil diperbesar menggunakan pengambilan sampel nearest-neighbor.
- Ganti `--out combined` dengan `--dry-run` untuk mendapatkan JSON di stdout tanpa membuat file. Eksekusi normal menyimpan peta yang sama ke `ids.json`, termasuk hash file untuk basis dan output. Nomor sumber dimulai dari 1. Sel kosong tidak memiliki entri peta.
- Setiap eksekusi memerlukan tujuan baru. Untuk mengubah pilihan, jalankan ulang dari basis asli Anda. Alat memeriksa input utuh yang identik dalam satu eksekusi. Alat tidak mencari duplikat di dalam penggabungan sebelumnya.

Kami menguji penggambaran ikon RPG Maker MV terhadap piksel asli untuk 64 slot yang ada dan seluruh 100 ikon baru. Pengujian terpisah mencakup 386 tambahan dari paket campuran. Untuk MZ, pastikan [IconSet.png](https://rpgmakerofficial.com/product/MZ_help-en/01_11_01.html) Anda menggunakan kisi di atas. Pengujian runtime kami hanya mencakup MV.

Simpan lisensi asli untuk setiap aset. Gunakan seni gabungan di game Anda sesuai ketentuan tersebut. Jangan unggah lembar gabungan yang berisi aset terbatas ke repositori publik.
