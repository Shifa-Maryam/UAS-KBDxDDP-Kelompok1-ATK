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


def minta_angka(pesan, minimal=None):
    teks = input(pesan).strip()
    if not teks.isdigit():
        print("Input harus berupa angka!")
        return None
    angka = int(teks)
    if minimal is not None and angka < minimal:
        print(f"Angka minimal adalah {minimal}.")
        return None
    return angka


def tampilkan_kategori():
    data = lihat_semua_kategori()
    print("\n--- DAFTAR KATEGORI ATK ---")
    if not data:
        print("Belum ada data kategori.")
        return
    for row in data:
        print(f"ID: {row['id']} | Kode: {row['code']} | Nama: {row['name']}")


def tampilkan_barang():
    data = lihat_semua_barang()
    print("\n--- DAFTAR BARANG ATK ---")
    if not data:
        print("Belum ada data barang.")
        return
    for row in data:
        print(
            f"ID: {row['id']} | SKU: {row['sku']} | {row['name']} "
            f"({row['kategori']}) | Harga: Rp{row['price']} | Stok: {row['stock']}"
        )


def menu_barang():
    while True:
        print("\n=== KELOLA BARANG ATK ===")
        print("1. Lihat Barang")
        print("2. Tambah Barang")
        print("3. Ubah Harga & Stok")
        print("4. Hapus Barang")
        print("0. Kembali")
        pilih = input("Pilih: ").strip()

        if pilih == "1":
            tampilkan_barang()
        elif pilih == "2":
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
            sukses, pesan = tambah_barang(sku, id_kat, nama, harga, stok)
            print(pesan)
        elif pilih == "3":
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
            print(pesan)
        elif pilih == "4":
            tampilkan_barang()
            id_brg = minta_angka("ID Barang yang dihapus: ", minimal=1)
            if id_brg is None:
                continue
            sukses, pesan = hapus_barang(id_brg)
            print(pesan)
        elif pilih == "0":
            break
        else:
            print("Pilihan tidak ada.")


def menu_kategori():
    while True:
        print("\n=== KELOLA KATEGORI ATK ===")
        print("1. Lihat Kategori")
        print("2. Tambah Kategori")
        print("3. Ubah Kategori")
        print("4. Hapus Kategori")
        print("0. Kembali")
        pilih = input("Pilih: ").strip()

        if pilih == "1":
            tampilkan_kategori()
        elif pilih == "2":
            kode = input("Kode Kategori (contoh CAT-BARU): ")
            nama = input("Nama Kategori: ")
            sukses, pesan = tambah_kategori(kode, nama)
            print(pesan)
        elif pilih == "3":
            tampilkan_kategori()
            id_kat = minta_angka("ID Kategori yang diubah: ", minimal=1)
            if id_kat is None:
                continue
            kode_baru = input("Kode Kategori baru: ")
            nama_baru = input("Nama Kategori baru: ")
            sukses, pesan = ubah_kategori(id_kat, kode_baru, nama_baru)
            print(pesan)
        elif pilih == "4":
            tampilkan_kategori()
            id_kat = minta_angka("ID Kategori yang dihapus: ", minimal=1)
            if id_kat is None:
                continue
            sukses, pesan = hapus_kategori(id_kat)
            print(pesan)
        elif pilih == "0":
            break
        else:
            print("Pilihan tidak ada.")


def menu_transaksi():
    while True:
        print("\n=== TRANSAKSI PENJUALAN ATK ===")
        print("1. Catat Transaksi Baru (Multi-Item)")
        print("2. Lihat Riwayat Transaksi")
        print("0. Kembali")
        pilih = input("Pilih: ").strip()

        if pilih == "1":
            keranjang = []
            while True:
                tampilkan_barang()
                id_brg = minta_angka(
                    "ID Barang (ketik 0 untuk selesai/bayar): ", minimal=0
                )
                if id_brg is None:
                    continue
                if id_brg == 0:
                    break

                jumlah = minta_angka("Jumlah beli: ", minimal=1)
                if jumlah is None:
                    continue

                sudah_ada = False
                for item in keranjang:
                    if item["item_id"] == id_brg:
                        item["qty"] += jumlah
                        sudah_ada = True
                        break
                if not sudah_ada:
                    keranjang.append({"item_id": id_brg, "qty": jumlah})

                print(
                    f"-> Barang ditambahkan ke keranjang ({len(keranjang)} jenis barang)."
                )

            if not keranjang:
                print("Transaksi dibatalkan (keranjang kosong).")
                continue

            sukses, pesan = buat_transaksi(keranjang)
            print(pesan)

        elif pilih == "2":
            data = lihat_riwayat_transaksi()
            print("\n--- RIWAYAT TRANSAKSI ---")
            if not data:
                print("Belum ada transaksi.")
                continue

            nota_saat_ini = None
            for row in data:
                if row["invoice_code"] != nota_saat_ini:
                    nota_saat_ini = row["invoice_code"]
                    print(
                        f"\n[{row['invoice_code']}] Tanggal: {row['created_at']} | "
                        f"Total Nota: Rp{row['total_amount']}"
                    )
                print(
                    f"   - {row['item_name']} | {row['qty']} x Rp{row['unit_price']} "
                    f"= Rp{row['subtotal']}"
                )

        elif pilih == "0":
            break
        else:
            print("Pilihan tidak ada.")


def menu_laporan():
    print("\n=== LAPORAN TOKO ATK ===")

    print("\n1. Rekap Stok & Nilai Barang per Kategori")
    for row in rekap_stok_per_kategori():
        print(
            f"- {row['kategori']}: {row['jumlah_jenis']} jenis barang | "
            f"Total stok: {row['total_stok']} | Nilai: Rp{row['nilai_stok']}"
        )

    print("\n2. Rekap Penjualan per Barang")
    for row in rekap_penjualan_barang():
        print(
            f"- {row['name']}: Terjual {row['total_terjual']} | "
            f"Pendapatan: Rp{row['total_pendapatan']}"
        )

    print("\n3. Barang Stok Menipis (<= 5)")
    low_stock = barang_stok_menipis(5)
    if not low_stock:
        print("- Semua stok aman.")
    for row in low_stock:
        print(f"- {row['name']}: sisa {row['stock']} buah")


def main():
    while True:
        print("\n=== APLIKASI TOKO ATK ===")
        print("1. Kelola Barang ATK")
        print("2. Kelola Kategori ATK")
        print("3. Transaksi Penjualan")
        print("4. Laporan")
        print("0. Keluar")
        pilih = input("Pilih menu: ").strip()

        if pilih == "1":
            menu_barang()
        elif pilih == "2":
            menu_kategori()
        elif pilih == "3":
            menu_transaksi()
        elif pilih == "4":
            menu_laporan()
        elif pilih == "0":
            print("Program selesai. Sampai jumpa!")
            break
        else:
            print("Pilihan tidak valid.")


if __name__ == "__main__":
    main()