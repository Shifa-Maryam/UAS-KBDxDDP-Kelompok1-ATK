Aplikasi TUI Toko ATK

(a) Deskripsi Aplikasi dan Studi Kasus
Aplikasi Text-based User Interface (TUI) Toko ATK ini dibuat menggunakan Python dan MySQL untuk membantu pengelolaan operasional toko Alat Tulis Kantor (ATK) lewat terminal.

Studi kasus yang diangkat adalah pencatatan inventaris dan penjualan harian toko ATK, mulai dari manajemen data barang (tambah, lihat, ubah harga/stok, hapus), pengelolaan kategori barang, pencatatan transaksi penjualan yang otomatis mengurangi stok dan menyimpan riwayat transaksi, hingga laporan rekapitulasi stok, penjualan, dan barang dengan stok menipis.

(b) Struktur Basis Data (Daftar Tabel dan Relasinya)
Basis data yang digunakan adalah MySQL (database pengujian: uas_kbd_ddp_atk).

Daftar Tabel:
- categories: menyimpan data kategori barang ATK (id, kode kategori, nama kategori).
- items: menyimpan data barang ATK (id, sku, category_id, nama barang, harga, stok).
- transactions dan transaction_items: menyimpan data transaksi penjualan (id, nomor nota, tanggal transaksi, item terjual, jumlah, total pembayaran).

Relasi Antar-Tabel:
- Tabel categories berelasi One-to-Many dengan tabel items melalui kolom foreign key kategori sehingga satu kategori dapat mencakup banyak barang ATK.
- Tabel items berelasi One-to-Many dengan tabel transaksi sehingga setiap transaksi penjualan mencatat barang yang dibeli dan otomatis mengurangi stok pada tabel items.

(c) Daftar Fitur Disertai Tangkapan Layar

1. Menu Utama dan Navigasi (Menu 0 - 4)
Menampilkan pilihan menu Kelola Barang ATK (1), Kelola Kategori ATK (2), Transaksi Penjualan (3), Laporan (4), dan Keluar (0), dilengkapi validasi input.
![Menu Utama dan Keluar](screenshots/menu-keluar.png)

2. Kelola Barang ATK (Menu 1)
Menampilkan daftar barang, menambah barang baru beserta validasi kategori/SKU, mengubah harga dan stok barang, serta menghapus barang beserta validasi ID barang.
![Kelola Barang ATK](screenshots/kelola-barang.png)

3. Kelola Kategori ATK (Menu 2)
Menampilkan daftar kategori barang dan menambahkan kategori baru ke dalam database.
![Kelola Kategori ATK](screenshots/kelola-kategori.png)

4. Transaksi Penjualan (Menu 3)
Mencatat transaksi penjualan baru dengan nomor nota otomatis dan perhitungan total harga, menampilkan riwayat transaksi, serta mengurangi stok barang terkait secara otomatis.
![Transaksi Penjualan](screenshots/transaksi.png)

5. Laporan Toko ATK (Menu 4)
Menampilkan rekapitulasi stok dan nilai barang per kategori, rekap penjualan per barang, serta daftar barang dengan stok menipis (<= 5).
![Laporan Toko ATK](screenshots/laporan.png)

(d) Pembagian Tugas Setiap Anggota
- Anggota 1 - Shifa (Pengkodean Fitur Inti TUI & CRUD Barang/Kategori): Membangun kerangka aplikasi TUI (main.py) dengan perulangan menu utama dan opsi keluar, validasi input pengguna, serta fitur CRUD kategori dan barang ATK (inventory_service.py) termasuk cek keunikan SKU dan relasi kategori (JOIN). Output: main.py, services/inventory_service.py, tabel categories dan items (sql/schema.sql), serta commit di branch sendiri dan PR.
- Anggota 2 - Mudi (Pengkodean Fitur Transaksi Penjualan ATK): Membangun fitur pencatatan transaksi penjualan (transaction_service.py), validasi ketersediaan stok, pengurangan stok otomatis saat transaksi berhasil, perhitungan total harga, dan riwayat transaksi menggunakan parameterized query. Output: services/transaction_service.py, tabel transactions (sql/schema.sql), skrip data sampel INSERT minimal 10 baris (sql/seed.sql), serta commit di branch sendiri dan PR.
- Anggota 3 - Shintya (Pengkodean Fitur Laporan & Query Agregasi): Membangun fitur laporan (report_service.py) yang memanfaatkan agregasi dan GROUP BY (rekap nilai aset dan stok per kategori, rekap penjualan per barang, serta daftar barang stok menipis) dan menyusun query SQL analitik. Output: services/report_service.py, skrip query JOIN dan GROUP BY (sql/queries.sql), serta commit di branch sendiri dan PR.
- Anggota 4 - Naoki (Branch: anggota4-readme-testing) (Laporan README.md & Testing Aplikasi): Menyusun laporan lengkap di README.md pada repository kelompok (deskripsi dan studi kasus ATK, struktur tabel dan relasi, daftar fitur dan tangkapan layar, pembagian tugas, serta cara instalasi dan menjalankan aplikasi), merapikan dokumentasi poin c, dan melakukan pengujian menyeluruh (CRUD, validasi input, transaksi dan stok, laporan, serta alur GitHub branch/PR). Output: README.md lengkap, catatan hasil pengujian dan tangkapan layar fitur, serta commit di branch sendiri dan PR.

(e) Cara Instalasi dan Cara Menjalankan Aplikasi

Instalasi:
1. Clone repository kelompok ke komputer lokal:
   git clone https://github.com/Shifa-Maryam/UAS-KBDxDDP-Kelompok1-ATK.git
   cd UAS-KBDxDDP-Kelompok1-ATK

2. Install library Python yang dibutuhkan:
   pip install -r requirements.txt

3. Aktifkan layanan MySQL lokal (misalnya melalui Laragon), lalu siapkan database dan tabel sesuai konfigurasi koneksi pada file db.py (pada pengujian digunakan database uas_kbd_ddp_atk).

Cara Menjalankan Aplikasi:
1. Buka terminal atau PowerShell pada folder proyek UAS-KBDxDDP-Kelompok1-ATK.
2. Pastikan service MySQL sudah aktif.
3. Jalankan perintah:
   python main.py