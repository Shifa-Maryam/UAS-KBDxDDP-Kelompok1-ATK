# Aplikasi TUI Toko ATK

Proyek aplikasi **Text-based User Interface (TUI)** untuk pengelolaan inventaris barang ATK, kategori, transaksi penjualan, dan laporan yang terintegrasi dengan database **MySQL**.

## Lingkungan & Konfigurasi Uji
- **Repositori / Branch:** `UAS-KBDxDDP-Kelompok1-ATK` (`anggota4-readme-testing`)
- **Bahasa & Runtime:** Python 3.10
- **Database:** MySQL (Laragon), database `uas_kbd_ddp_atk` (disalin dari `atk_capstone`)

## Kendala Lingkungan yang Diatasi
1. **Koneksi MySQL Gagal (`10061`):** Layanan MySQL di Laragon belum aktif saat awal pengujian -> diatasi dengan menyalakan layanan MySQL pada Laragon.
2. **Database Belum Tersedia (`Unknown database 'uas_kbd_ddp_atk'`):** Diatasi dengan membuat database `uas_kbd_ddp_atk` di MySQL lokal.
3. **Tabel Belum Ada (`Table 'uas_kbd_ddp_atk.items' doesn't exist`):** Diatasi dengan menyalin struktur dan data dari `atk_capstone` ke `uas_kbd_ddp_atk`.

## Hasil Pengujian Fungsional
- **Menu Utama & Keluar (`0`):** Navigasi menu berjalan lancar, input tidak valid tertangani tanpa *crash*, dan keluar program menampilkan pesan penutup bersih (`Program selesai. Sampai jumpa!`).
- **Kelola Barang ATK (`1`):** *Lihat Barang*, *Tambah Barang* (termasuk validasi SKU/kategori tidak valid), *Ubah Harga & Stok*, dan *Hapus Barang* (termasuk validasi ID tidak ditemukan seperti `22`) berjalan sesuai harapan.
- **Kelola Kategori ATK (`2`):** *Lihat Kategori* dan *Tambah Kategori* (contoh `CAT-NAO` / `Hardware`) berhasil disimpan dan tampil pada daftar kategori.
- **Transaksi Penjualan (`3`):** Pencatatan transaksi baru menghasilkan nomor nota otomatis & total pembayaran yang sesuai, muncul di *Riwayat Transaksi*, dan otomatis mengurangi stok barang terkait.
- **Laporan (`4`):** Menampilkan rekap stok & nilai per kategori, rekap penjualan per barang, serta daftar barang stok menipis (`<= 5`) sesuai data terkini.
