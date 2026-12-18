# Sistem Manajemen TUI Toko ATK

## (a) Deskripsi sistem dan Studi Kasus
sistem Text-based User Interface (TUI) Toko ATK ini dibuat menggunakan Python dan MySQL untuk membantu pengelolaan operasional toko Alat Tulis Kantor (ATK) melalui terminal.

Studi kasus yang diangkat mencakup pencatatan inventaris dan penjualan harian toko ATK: pengelolaan barang (lihat, tambah, ubah harga/stok, hapus), pengelolaan kategori (lihat, tambah, ubah, hapus), transaksi penjualan multi-item (keranjang belanja) dengan pencatatan harga satuan saat transaksi, pengurangan stok otomatis, serta laporan rekapitulasi stok, penjualan, dan peringatan stok menipis.

## (b) Struktur Basis Data (Daftar Tabel dan Relasinya)
Basis data yang digunakan adalah MySQL (database: uas_kbd_ddp_atk).

### Daftar Tabel
- categories: menyimpan data kategori barang ATK (id, code, name).
- items: menyimpan data barang ATK (id, sku, category_id, name, price, stock).
- transactions: menyimpan nota transaksi penjualan (id, invoice_code, total_amount, created_at).
- transaction_details: menyimpan rincian item pada setiap nota transaksi (id, transaction_id, item_id, qty, unit_price, subtotal).

### Relasi Antar-Tabel
- categories -> items (One-to-Many): melalui category_id pada items untuk mengelompokkan barang berdasarkan kategori.
- transactions -> transaction_details (One-to-Many): melalui transaction_id agar satu nota dapat memuat beberapa item.
- items -> transaction_details (One-to-Many): melalui item_id agar satu transaton detail memiliki lebih dari satu item

## (c) Daftar Fitur Disertai Tangkapan Layar

### 1. Menu Utama dan Navigasi (Menu 0 - 4)
Menampilkan pilihan menu Kelola Barang ATK (1), Kelola Kategori ATK (2), Transaksi Penjualan (3), Laporan (4), dan Keluar (0) dengan validasi input.

![Menu Utama dan Keluar](screenshots/menu-keluar.png)

### 2. Kelola Barang ATK (Menu 1)
Menampilkan daftar barang beserta informasinya serta alur tambah, ubah harga/stok, dan hapus barang sesuai aturan relasi data.

![Daftar Barang ATK](screenshots/daftar-barang.png)

### 3. Kelola Kategori ATK (Menu 2)
Menampilkan daftar kategori serta alur tambah, ubah, dan hapus kategori sesuai aturan relasi dengan barang.

![Daftar Kategori ATK](screenshots/daftar-kategori.png)

### 4. Transaksi Penjualan Multi-Item (Menu 3)
Mencatat transaksi penjualan berbasis keranjang (multi-item), pembuatan kode nota, penyimpanan harga transaksi, pembaruan stok, serta tampilan riwayat transaksi.

| Alur Transaksi | Tangkapan Layar |
| :--- | :--- |
| Input / Proses Transaksi | ![Menu Transaksi](screenshots/menu-transaksi.png) |
| Riwayat Transaksi | ![Riwayat Transaksi](screenshots/riwayat-transaksi.png) |

### 5. Laporan Toko ATK (Menu 4)
Menampilkan rekapitulasi stok dan nilai aset per kategori, rekap penjualan per barang, serta daftar barang dengan stok menipis (sesuaikan ambang batas dengan kode terbaru).

| Alur Laporan | Tangkapan Layar |
| :--- | :--- |
| Ringkasan Laporan (1) | ![Menu Laporan 1](screenshots/menu-laporan.png) |
| Detail Laporan (2) | ![Menu Laporan 2](screenshots/menu-laporan2.png) |

## (d) Pembagian Tugas Setiap Anggota
- Anggota 1 - Shifa: Kerangka TUI (main.py)
- Anggota 2 - Mudi: Fitur transaksi penjualan (services/transaction_service.py), struktur transaksi/detail transaksi, dan seeder.
- Anggota 3 - Shintya: Fitur laporan (services/report_service.py).
- Anggota 4 - Naoki: Pembuatan laporan readme.md.

## (e) Cara Instalasi dan Cara Menjalankan sistem

### Instalasi
1. Clone repository kelompok ke komputer lokal:
   git clone https://github.com/Shifa-Maryam/UAS-KBDxDDP-Kelompok1-ATK.git
   cd UAS-KBDxDDP-Kelompok1-ATK
   python -m venv .venv
   # Windows (PowerShell / Command Prompt)
   .venv\Scripts\activate
   # macOS / Linux
   source .venv/bin/activate
   pip install rich mysql-connector-
2. Install dependensi Python:
   pip install -r requirements.txt
3. Aktifkan layanan MySQL lokal (misalnya melalui Laragon) dan jalankan python seed.py

### Cara Menjalankan sistem
1. Buka terminal (CMD atau PowerShell) di folder proyek UAS-KBDxDDP-Kelompok1-ATK.
2. Pastikan layanan MySQL aktif.
3. Jalankan:
   python main.py