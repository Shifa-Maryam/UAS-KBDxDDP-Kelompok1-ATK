from datetime import datetime
from db import db_connection
import mysql.connector


def buat_transaksi(item_id, jumlah):
    if jumlah <= 0:
        return False, "Jumlah beli harus lebih dari 0."

    conn = db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT id, name, price, stock FROM items WHERE id = %s", (item_id,))
    barang = cursor.fetchone()

    if barang is None:
        cursor.close()
        conn.close()
        return False, "Barang tidak ditemukan."

    if barang["stock"] < jumlah:
        cursor.close()
        conn.close()
        return False, f"Stok tidak cukup! Stok tersisa: {barang['stock']}."

    total_harga = barang["price"] * jumlah
    kode_nota = "INV-" + datetime.now().strftime("%Y%m%d%H%M%S")

    cursor.execute(
        "UPDATE items SET stock = stock - %s WHERE id = %s",
        (jumlah, item_id),
    )

    cursor.execute(
        """
        INSERT INTO transactions (invoice_code, item_id, qty, total_price)
        VALUES (%s, %s, %s, %s)
        """,
        (kode_nota, item_id, jumlah, total_harga),
    )

    conn.commit()
    cursor.close()
    conn.close()
    return True, f"Transaksi berhasil! Nota: {kode_nota}, Total: Rp{total_harga}"


def lihat_riwayat_transaksi():
    conn = db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(
        """
        SELECT transactions.invoice_code, items.name, transactions.qty,
               transactions.total_price, transactions.created_at
        FROM transactions
        JOIN items ON transactions.item_id = items.id
        ORDER BY transactions.id DESC
        """
    )
    hasil = cursor.fetchall()
    cursor.close()
    conn.close()
    return hasil