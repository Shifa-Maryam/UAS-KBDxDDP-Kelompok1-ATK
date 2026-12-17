from rich.align import Align
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from services.inventory_service import (
    hapus_barang,
    hapus_kategori,
    lihat_semua_barang,
    lihat_semua_kategori,
    tambah_barang,
    tambah_kategori,
    ubah_barang,
    ubah_kategori,
)
from services.report_service import (
    barang_stok_menipis,
    rekap_penjualan_barang,
    rekap_stok_per_kategori,
)
from services.transaction_service import buat_transaksi, lihat_riwayat_transaksi

# console menjadi pintu utama untuk mencetak teks, tabel, dan panel berwarna dari rich.
console = Console()


def minta_angka(pesan, minimal=None):
    # ambil teks dari pengguna dan buang spasi di kedua ujungnya.
    teks = input(pesan).strip()
    # isdigit memastikan input hanya berisi angka sebelum diubah menjadi integer.
    if not teks.isdigit():
        console.print("Input harus berupa angka!", style="red")
        return None
    angka = int(teks)
    # batas minimal bersifat opsional, misalnya harga minimal 1 atau stok minimal 0.
    if minimal is not None and angka < minimal:
        console.print(f"Angka minimal adalah {minimal}.", style="red")
        return None
    return angka


def tampilkan_kategori():
    # minta data kategori ke service lalu siapkan judul daftar.
    data = lihat_semua_kategori()
    console.print("\n--- DAFTAR KATEGORI ATK ---", style="bold blue")
    if not data:
        console.print("Belum ada data kategori.", style="yellow")
        return
    # buat tabel dengan kolom yang sesuai dengan data kategori.
    tabel = Table(header_style="bold white")
    tabel.add_column("ID")
    tabel.add_column("Kode")
    tabel.add_column("Nama")
    for row in data:
        # ubah nilai id menjadi teks agar dapat dimasukkan ke sel tabel.
        tabel.add_row(str(row["id"]), str(row["code"]), str(row["name"]))
    console.print(tabel)


def tampilkan_barang():
    # ambil daftar barang yang sudah dilengkapi nama kategorinya.
    data = lihat_semua_barang()
    console.print("\n--- DAFTAR BARANG ATK ---", style="bold blue")
    if not data:
        console.print("Belum ada data barang.", style="yellow")
        return
    # susun kolom informasi barang sebelum mengisi baris-barisnya.
    tabel = Table(header_style="bold white")
    tabel.add_column("ID")
    tabel.add_column("SKU")
    tabel.add_column("Nama")
    tabel.add_column("Kategori")
    tabel.add_column("Harga")
    tabel.add_column("Stok")
    for row in data:
        # setiap baris tabel mewakili satu barang dari hasil database.
        tabel.add_row(
            str(row["id"]),
            str(row["sku"]),
            str(row["name"]),
            str(row["kategori"]),
            f"Rp{row['price']}",
            str(row["stock"]),
        )
    console.print(tabel)


def menu_barang():
    # menu terus ditampilkan sampai pengguna memilih kembali atau keluar dari submenu.
    while True:
        console.print(Panel(Align.center("KELOLA BARANG ATK"), style="bold blue"))
        console.print("[blue]1.[/blue] Lihat Barang")
        console.print("[blue]2.[/blue] Tambah Barang")
        console.print("[blue]3.[/blue] Ubah Harga & Stok")
        console.print("[blue]4.[/blue] Hapus Barang")
        console.print("[blue]0.[/blue] Kembali")
        pilih = input("Pilih: ").strip()

        # setiap pilihan mengarahkan pengguna ke satu aksi pengelolaan barang.
        if pilih == "1":
            tampilkan_barang()
        elif pilih == "2":
            # tampilkan kategori agar pengguna dapat menentukan kategori barang baru.
            tampilkan_kategori()
            sku = input("Kode SKU (contoh PUL-011): ")
            id_kat = minta_angka("ID Kategori: ", minimal=1)
            if id_kat is None:
                continue
            nama = input("Nama Barang: ")
            harga = minta_angka("Harga: ", minimal=1)
            if harga is None:
                continue
            stok = minta_angka("Stok: ", minimal=0)
            if stok is None:
                continue
            # service memvalidasi lalu menyimpan barang; pesan hasil diberi warna sesuai status.
            sukses, pesan = tambah_barang(sku, id_kat, nama, harga, stok)
            console.print(pesan, style="green" if sukses else "red", markup=False)
        elif pilih == "3":
            # minta id barang dan data baru; input tidak valid membuat formulir diulang.
            tampilkan_barang()
            id_brg = minta_angka("ID Barang yang diubah: ", minimal=1)
            if id_brg is None:
                continue
            harga = minta_angka("Harga baru: ", minimal=1)
            if harga is None:
                continue
            stok = minta_angka("Stok baru: ", minimal=0)
            if stok is None:
                continue
            sukses, pesan = ubah_barang(id_brg, harga, stok)
            console.print(pesan, style="green" if sukses else "red", markup=False)
        elif pilih == "4":
            # tampilkan daftar agar id barang yang akan dihapus dapat dipilih.
            tampilkan_barang()
            id_brg = minta_angka("ID Barang yang dihapus: ", minimal=1)
            if id_brg is None:
                continue
            sukses, pesan = hapus_barang(id_brg)
            console.print(pesan, style="green" if sukses else "red", markup=False)
        elif pilih == "0":
            # break menghentikan while dan kembali ke menu utama.
            break
        else:
            console.print("Pilihan tidak ada.", style="red")


def menu_kategori():
    # pola submenu ini sama: tampilkan pilihan berulang sampai pengguna kembali.
    while True:
        console.print(Panel(Align.center("KELOLA KATEGORI ATK"), style="bold blue"))
        console.print("[blue]1.[/blue] Lihat Kategori")
        console.print("[blue]2.[/blue] Tambah Kategori")
        console.print("[blue]3.[/blue] Ubah Kategori")
        console.print("[blue]4.[/blue] Hapus Kategori")
        console.print("[blue]0.[/blue] Kembali")
        pilih = input("Pilih: ").strip()

        # pilih aksi kategori, lalu serahkan penyimpanan atau penghapusan ke service.
        if pilih == "1":
            tampilkan_kategori()
        elif pilih == "2":
            kode = input("Kode Kategori (contoh CAT-BARU): ")
            nama = input("Nama Kategori: ")
            sukses, pesan = tambah_kategori(kode, nama)
            console.print(pesan, style="green" if sukses else "red", markup=False)
        elif pilih == "3":
            tampilkan_kategori()
            id_kat = minta_angka("ID Kategori yang diubah: ", minimal=1)
            if id_kat is None:
                continue
            kode_baru = input("Kode Kategori baru: ")
            nama_baru = input("Nama Kategori baru: ")
            sukses, pesan = ubah_kategori(id_kat, kode_baru, nama_baru)
            console.print(pesan, style="green" if sukses else "red", markup=False)
        elif pilih == "4":
            # daftar kategori membantu memastikan id yang dihapus memang terlihat.
            tampilkan_kategori()
            id_kat = minta_angka("ID Kategori yang dihapus: ", minimal=1)
            if id_kat is None:
                continue
            sukses, pesan = hapus_kategori(id_kat)
            console.print(pesan, style="green" if sukses else "red", markup=False)
        elif pilih == "0":
            break
        else:
            console.print("Pilihan tidak ada.", style="red")


def menu_transaksi():
    # submenu ini bisa membuat transaksi baru atau menampilkan transaksi yang sudah tersimpan.
    while True:
        console.print(Panel(Align.center("TRANSAKSI PENJUALAN ATK"), style="bold blue"))
        console.print("[blue]1.[/blue] Catat Transaksi Baru (Multi-Item)")
        console.print("[blue]2.[/blue] Lihat Riwayat Transaksi")
        console.print("[blue]0.[/blue] Kembali")
        pilih = input("Pilih: ").strip()

        if pilih == "1":
            # keranjang menyimpan pasangan id barang dan jumlah yang akan dibeli.
            keranjang = []
            while True:
                # tampilkan pilihan barang lagi setiap kali pengguna menambah item.
                tampilkan_barang()
                id_brg = minta_angka(
                    "ID Barang (ketik 0 untuk selesai/bayar): ", minimal=0
                )
                if id_brg is None:
                    continue
                if id_brg == 0:
                    # angka nol menandai bahwa pengguna selesai memilih barang.
                    break

                jumlah = minta_angka("Jumlah beli: ", minimal=1)
                if jumlah is None:
                    continue

                sudah_ada = False
                # jika barang yang sama dipilih lagi, jumlahnya digabung agar tidak berulang.
                for item in keranjang:
                    if item["item_id"] == id_brg:
                        item["qty"] += jumlah
                        sudah_ada = True
                        break
                if not sudah_ada:
                    keranjang.append({"item_id": id_brg, "qty": jumlah})

                console.print(
                    f"-> Barang ditambahkan ke keranjang ({len(keranjang)} jenis barang).",
                    style="blue",
                )

            if not keranjang:
                # transaksi kosong tidak dikirim ke service.
                console.print("Transaksi dibatalkan (keranjang kosong).", style="yellow")
                continue

            # service memvalidasi stok, menyimpan nota, dan memperbarui stok.
            sukses, pesan = buat_transaksi(keranjang)
            console.print(pesan, style="green" if sukses else "red", markup=False)

        elif pilih == "2":
            # ambil semua rincian transaksi untuk ditampilkan dalam tabel riwayat.
            data = lihat_riwayat_transaksi()
            console.print("\n--- RIWAYAT TRANSAKSI ---", style="bold blue")
            if not data:
                console.print("Belum ada transaksi.", style="yellow")
                continue

            tabel = Table(header_style="bold white")
            tabel.add_column("Nota")
            tabel.add_column("Tanggal")
            tabel.add_column("Barang")
            tabel.add_column("Qty")
            tabel.add_column("Harga")
            tabel.add_column("Subtotal")
            tabel.add_column("Total Nota")

            nota_saat_ini = None
            for row in data:
                # judul nota hanya diisi pada baris pertama tiap nota agar tabel mudah dibaca.
                if row["invoice_code"] != nota_saat_ini:
                    nota_saat_ini = row["invoice_code"]
                    tabel.add_section()
                    nota = str(row["invoice_code"])
                    tanggal = str(row["created_at"])
                    total = f"Rp{row['total_amount']}"
                else:
                    nota = tanggal = total = ""
                tabel.add_row(
                    nota,
                    tanggal,
                    str(row["item_name"]),
                    str(row["qty"]),
                    f"Rp{row['unit_price']}",
                    f"Rp{row['subtotal']}",
                    total,
                )
            console.print(tabel)

        elif pilih == "0":
            break
        else:
            console.print("Pilihan tidak ada.", style="red")


def menu_laporan():
    # setiap bagian berikut meminta satu jenis laporan lalu mencetak hasilnya.
    console.print(Panel(Align.center("LAPORAN UD. DEA ATK"), style="bold blue"))

    # laporan pertama merangkum stok dan nilai barang per kategori.
    console.print("\n1. Rekap Stok & Nilai Barang per Kategori", style="bold blue")
    tabel = Table(header_style="bold white")
    tabel.add_column("Kategori")
    tabel.add_column("Jumlah Jenis")
    tabel.add_column("Total Stok")
    tabel.add_column("Nilai")
    for row in rekap_stok_per_kategori():
        tabel.add_row(
            str(row["kategori"]),
            str(row["jumlah_jenis"]),
            str(row["total_stok"]),
            f"Rp{row['nilai_stok']}",
        )
    console.print(tabel)

    # laporan kedua merangkum jumlah barang terjual dan pendapatan tiap barang.
    console.print("\n2. Rekap Penjualan per Barang", style="bold blue")
    tabel = Table(header_style="bold white")
    tabel.add_column("Barang")
    tabel.add_column("Terjual")
    tabel.add_column("Pendapatan")
    for row in rekap_penjualan_barang():
        tabel.add_row(
            str(row["name"]),
            str(row["total_terjual"]),
            f"Rp{row['total_pendapatan']}",
        )
    console.print(tabel)

    # laporan terakhir menyoroti barang dengan stok paling banyak lima atau kurang.
    console.print("\n3. Barang Stok Menipis (<= 5)", style="bold blue")
    low_stock = barang_stok_menipis(5)
    if not low_stock:
        console.print("- Semua stok aman.", style="green")
    tabel = Table(header_style="bold white")
    tabel.add_column("Barang")
    tabel.add_column("Sisa Stok")
    for row in low_stock:
        tabel.add_row(str(row["name"]), f"{row['stock']} buah")
    if low_stock:
        console.print(tabel)


def main():
    # perulangan ini menjadi pengatur utama yang menampilkan dan menjalankan menu pilihan.
    while True:
        console.print(Panel(Align.center("UD. DEA ATK"), style="bold blue"))
        console.print("[blue]1.[/blue] Kelola Barang ATK")
        console.print("[blue]2.[/blue] Kelola Kategori ATK")
        console.print("[blue]3.[/blue] Transaksi Penjualan")
        console.print("[blue]4.[/blue] Laporan")
        console.print("[blue]0.[/blue] Keluar")
        pilih = input("Pilih menu: ").strip()

        # jalankan submenu sesuai nomor yang dipilih pengguna.
        if pilih == "1":
            menu_barang()
        elif pilih == "2":
            menu_kategori()
        elif pilih == "3":
            menu_transaksi()
        elif pilih == "4":
            menu_laporan()
        elif pilih == "0":
            # break menghentikan program setelah pesan penutup ditampilkan.
            console.print("Program selesai. Sampai jumpa!", style="bold green")
            break
        else:
            console.print("Pilihan tidak valid.", style="red")


if __name__ == "__main__":
    # kondisi ini menjalankan menu hanya saat main.py dijalankan langsung, bukan saat diimpor.
    main()