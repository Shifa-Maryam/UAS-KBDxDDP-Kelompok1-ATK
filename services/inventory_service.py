from db import db_connection
import mysql.connector


# pola umum modul ini: buka koneksi dan cursor, jalankan perintah, lalu ambil hasil atau simpan perubahan.
# parameter pada query selalu dikirim terpisah agar nilai input diperlakukan sebagai data, bukan perintah sql.
def lihat_semua_kategori():
    # ambil semua kategori dalam urutan id supaya tampilannya konsisten.
    conn = db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT id, code, name FROM categories ORDER BY id ASC")
    # dictionary=True membuat tiap baris bisa dibaca memakai nama kolom, misalnya row["name"].
    hasil = cursor.fetchall()
    cursor.close()
    conn.close()
    return hasil


def tambah_kategori(kode, nama):
    # rapikan input sebelum disimpan agar kode seragam dan spasi tepi tidak ikut tersimpan.
    kode = kode.strip().upper()
    nama = nama.strip()

    # hentikan proses lebih awal jika salah satu data wajib belum diisi.
    if kode == "" or nama == "":
        return False, "Kode dan nama kategori tidak boleh kosong."

    conn = db_connection()
    cursor = conn.cursor()
    try:
        # simpan kategori baru; database menjaga agar kode kategori tidak duplikat.
        cursor.execute(
            "INSERT INTO categories (code, name) VALUES (%s, %s)",
            (kode, nama),
        )
        conn.commit()
        return True, "Kategori berhasil ditambahkan."
    except mysql.connector.IntegrityError:
        # pelanggaran aturan unik ditampilkan sebagai pesan yang mudah dipahami pengguna.
        return False, "Kode kategori sudah ada, gunakan kode lain."
    finally:
        # blok finally tetap berjalan agar cursor dan koneksi tidak dibiarkan terbuka.
        cursor.close()
        conn.close()


def ubah_kategori(category_id, kode_baru, nama_baru):
    # rapikan dua nilai teks yang akan menggantikan data kategori lama.
    kode_baru = kode_baru.strip().upper()
    nama_baru = nama_baru.strip()

    # data kosong tidak diteruskan ke database.
    if kode_baru == "" or nama_baru == "":
        return False, "Kode dan nama kategori baru tidak boleh kosong."

    conn = db_connection()
    cursor = conn.cursor()
    try:
        # perbarui kategori yang id-nya sesuai dengan pilihan pengguna.
        cursor.execute(
            "UPDATE categories SET code = %s, name = %s WHERE id = %s",
            (kode_baru, nama_baru, category_id),
        )
        conn.commit()
        # rowcount bernilai nol jika tidak ada baris dengan id tersebut yang berubah.
        if cursor.rowcount == 0:
            return False, "ID kategori tidak ditemukan."
        return True, "Kategori berhasil diubah."
    except mysql.connector.IntegrityError:
        # kode yang sudah dipakai kategori lain tidak boleh digunakan kembali.
        return False, "Kode kategori sudah digunakan oleh kategori lain."
    finally:
        cursor.close()
        conn.close()


def hapus_kategori(category_id):
    # hapus kategori berdasarkan id dan periksa apakah barisnya memang ditemukan.
    conn = db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM categories WHERE id = %s", (category_id,))
        conn.commit()
        if cursor.rowcount == 0:
            return False, "ID kategori tidak ditemukan."
        return True, "Kategori berhasil dihapus."
    except mysql.connector.IntegrityError:
        # database menolak penghapusan jika kategori masih menjadi acuan barang.
        return False, "Kategori tidak bisa dihapus karena masih digunakan oleh data barang."
    finally:
        cursor.close()
        conn.close()


def lihat_semua_barang():
    # gabungkan barang dengan kategori agar hasilnya menyertakan nama kategori, bukan hanya id.
    conn = db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(
        """
        SELECT items.id, items.sku, items.name, categories.name AS kategori, items.price, items.stock
        FROM items
        JOIN categories ON items.category_id = categories.id
        ORDER BY items.id ASC
        """
    )
    # ambil seluruh baris hasil query, lalu tutup sumber daya sebelum mengembalikan data.
    hasil = cursor.fetchall()
    cursor.close()
    conn.close()
    return hasil


def tambah_barang(sku, category_id, nama, harga, stok):
    # rapikan teks terlebih dahulu agar data tersimpan dengan format yang konsisten.
    sku = sku.strip().upper()
    nama = nama.strip()

    # validasi ini mencegah data kosong, harga nol, dan stok bernilai negatif.
    if sku == "" or nama == "":
        return False, "SKU dan nama barang tidak boleh kosong."
    if harga <= 0:
        return False, "Harga harus lebih dari 0."
    if stok < 0:
        return False, "Stok tidak boleh kurang dari 0."

    conn = db_connection()
    cursor = conn.cursor()
    try:
        # masukkan data barang; category_id menghubungkan barang ke kategori yang dipilih.
        cursor.execute(
            """
            INSERT INTO items (sku, category_id, name, price, stock)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (sku, category_id, nama, harga, stok),
        )
        conn.commit()
        return True, "Barang ATK berhasil ditambahkan."
    except mysql.connector.IntegrityError:
        # kesalahan aturan relasi atau nilai unik dijelaskan sebagai pesan untuk pengguna.
        return False, "SKU sudah dipakai atau ID kategori tidak ditemukan."
    finally:
        cursor.close()
        conn.close()


def ubah_barang(item_id, harga_baru, stok_baru):
    # harga harus positif dan stok boleh nol, tetapi tidak boleh negatif.
    if harga_baru <= 0:
        return False, "Harga baru harus lebih dari 0."
    if stok_baru < 0:
        return False, "Stok baru tidak boleh kurang dari 0."

    conn = db_connection()
    cursor = conn.cursor()
    # ubah harga dan stok pada barang yang memiliki id sesuai input.
    cursor.execute(
        "UPDATE items SET price = %s, stock = %s WHERE id = %s",
        (harga_baru, stok_baru, item_id),
    )
    conn.commit()
    jumlah_diubah = cursor.rowcount
    cursor.close()
    conn.close()

    # laporkan id yang tidak ditemukan, atau keberhasilan jika ada baris yang berubah.
    if jumlah_diubah == 0:
        return False, "ID barang tidak ditemukan."
    return True, "Data barang berhasil diubah."


def hapus_barang(item_id):
    # hapus barang berdasarkan id; riwayat transaksi dapat membatasi penghapusan ini.
    conn = db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM items WHERE id = %s", (item_id,))
        conn.commit()
        if cursor.rowcount == 0:
            return False, "ID barang tidak ditemukan."
        return True, "Barang berhasil dihapus."
    except mysql.connector.IntegrityError:
        # barang yang tercatat dalam transaksi lama perlu dipertahankan untuk menjaga riwayat.
        return False, "Barang tidak bisa dihapus karena sudah pernah dipakai di transaksi."
    finally:
        cursor.close()
        conn.close()