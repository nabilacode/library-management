# Library Management System

Aplikasi manajemen perpustakaan berbasis terminal (CLI) yang dibuat dengan Python dan konsep Pemrograman Berbasis Objek (PBO). Data disimpan dalam berkas JSON, sehingga tetap ada setelah program ditutup dan dibuka kembali.

Proyek akhir mata kuliah Pemrograman Berbasis Objek.

## Fitur

**Admin**
- Kelola data buku (tambah, tampil, cari, ubah, hapus)
- Kelola data anggota
- Proses peminjaman dan pengembalian buku
- Hitung denda keterlambatan dan konfirmasi pembayaran denda
- Riwayat transaksi dan laporan perpustakaan

**Anggota**
- Registrasi dan login
- Melihat dan mencari katalog buku
- Mengajukan pembayaran denda dan melihat riwayat pembayaran
- Pengingat jatuh tempo

Aturan: maksimal 5 buku per anggota, durasi pinjam 14 hari, denda Rp500 per hari keterlambatan. Password anggota disimpan dalam bentuk hash (PBKDF2-HMAC-SHA256).

## Cara menjalankan

Kebutuhan: Python 3.8 atau lebih baru. Tidak ada library tambahan.

```bash
git clone https://github.com/nabilacode/library-management.git
cd library-management
python main.py
```

Jalankan dari folder utama proyek karena program membaca berkas di folder `STORAGE/`. Di beberapa sistem perintahnya `python3 main.py`.

## Akun contoh

Data di folder `STORAGE/` hanyalah data contoh (bukan data pribadi).

| Peran | Username | Password |
|---|---|---|
| Admin | admin | admin123 |
| Anggota | selena| pbkdf2$0c5b870fd4d1568fd766c112b73c6dfb$3411be53219c74e07bd0681d30fbcb31d7185e429e2b07e71bb31ab9b08b9189 |
| Anggota | bliyaw | 12345678 |

## Struktur proyek

```
library-management/
├── main.py              # menu utama, login, menu admin dan anggota
├── MODELS/              # class model: Transaksi, Peminjaman, Pengembalian, Buku, Anggota, Admin, konstanta
├── SERVICES/            # class layanan: Perpustakaan, PenyimpananJSON, manajemen, layanan, laporan, autentikasi
└── STORAGE/             # data contoh: buku.json, anggota.json, transaksi.json, admin.json
```

## Penerapan OOP

- **Encapsulation**: atribut internal dengan `_` dan `__`, diakses lewat `@property`.
- **Inheritance**: `Peminjaman` dan `Pengembalian` mewarisi `Transaksi`.
- **Polymorphism**: method `proses()` dan `ringkasan()` berperilaku berbeda di tiap class turunan.
- **Abstraction**: `Transaksi` adalah abstract class (`ABC`) dengan method abstrak `proses()` dan `to_dict()`.

## Penyimpanan data

Class `PenyimpananJSON` membaca dan menulis berkas JSON. Class `Perpustakaan` memuat data ke memori saat program mulai dan menyimpannya kembali setiap ada perubahan. Untuk mengembalikan data ke kondisi awal, salin ulang berkas dari folder `STORAGE/` repository ini.

## Anggota kelompok

-	Finanda Susita (F1E325003)
-	Fransisco Anggraino (F1E3264)
-	Nabila Lidyan Nisa ( F1E325037) 
