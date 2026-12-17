from db import db_connection
import mysql.connector


def lihat_semua_kategori():
    conn = db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT id, code, name FROM categories ORDER BY id ASC")
    hasil = cursor.fetchall()
    cursor.close()
    conn.close()
    return hasil


def tambah_kategori(kode, nama):
    kode = kode.strip().upper()
    nama = nama.strip()

    if kode == "" or nama == "":
        return False, "Kode dan nama kategori tidak boleh kosong."

    conn = db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO categories (code, name) VALUES (%s, %s)",
            (kode, nama),
        )
        conn.commit()
        return True, "Kategori berhasil ditambahkan."
    except mysql.connector.IntegrityError:
        return False, "Kode kategori sudah ada, gunakan kode lain."
    finally:
        cursor.close()
        conn.close()


def ubah_kategori(category_id, kode_baru, nama_baru):
    kode_baru = kode_baru.strip().upper()
    nama_baru = nama_baru.strip()

    if kode_baru == "" or nama_baru == "":
        return False, "Kode dan nama kategori baru tidak boleh kosong."

    conn = db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "UPDATE categories SET code = %s, name = %s WHERE id = %s",
            (kode_baru, nama_baru, category_id),
        )
        conn.commit()
        if cursor.rowcount == 0:
            return False, "ID kategori tidak ditemukan."
        return True, "Kategori berhasil diubah."
    except mysql.connector.IntegrityError:
        return False, "Kode kategori sudah digunakan oleh kategori lain."
    finally:
        cursor.close()
        conn.close()


def hapus_kategori(category_id):
    conn = db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM categories WHERE id = %s", (category_id,))
        conn.commit()
        if cursor.rowcount == 0:
            return False, "ID kategori tidak ditemukan."
        return True, "Kategori berhasil dihapus."
    except mysql.connector.IntegrityError:
        return False, "Kategori tidak bisa dihapus karena masih digunakan oleh data barang."
    finally:
        cursor.close()
        conn.close()


def lihat_semua_barang():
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
    hasil = cursor.fetchall()
    cursor.close()
    conn.close()
    return hasil


def tambah_barang(sku, category_id, nama, harga, stok):
    sku = sku.strip().upper()
    nama = nama.strip()

    if sku == "" or nama == "":
        return False, "SKU dan nama barang tidak boleh kosong."
    if harga <= 0:
        return False, "Harga harus lebih dari 0."
    if stok < 0:
        return False, "Stok tidak boleh kurang dari 0."

    conn = db_connection()
    cursor = conn.cursor()
    try:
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
        return False, "SKU sudah dipakai atau ID kategori tidak ditemukan."
    finally:
        cursor.close()
        conn.close()


def ubah_barang(item_id, harga_baru, stok_baru):
    if harga_baru <= 0:
        return False, "Harga baru harus lebih dari 0."
    if stok_baru < 0:
        return False, "Stok baru tidak boleh kurang dari 0."

    conn = db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE items SET price = %s, stock = %s WHERE id = %s",
        (harga_baru, stok_baru, item_id),
    )
    conn.commit()
    jumlah_diubah = cursor.rowcount
    cursor.close()
    conn.close()

    if jumlah_diubah == 0:
        return False, "ID barang tidak ditemukan."
    return True, "Data barang berhasil diubah."


def hapus_barang(item_id):
    conn = db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM items WHERE id = %s", (item_id,))
        conn.commit()
        if cursor.rowcount == 0:
            return False, "ID barang tidak ditemukan."
        return True, "Barang berhasil dihapus."
    except mysql.connector.IntegrityError:
        return False, "Barang tidak bisa dihapus karena sudah pernah dipakai di transaksi."
    finally:
        cursor.close()
        conn.close()