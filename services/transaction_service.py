from datetime import datetime
import uuid
from db import db_connection
import mysql.connector


def buat_transaksi(keranjang):
    """
    Parameter keranjang berupa list of dict:
    [{"item_id": 1, "qty": 2}, {"item_id": 3, "qty": 1}]
    """
    if not keranjang:
        return False, "Keranjang belanja tidak boleh kosong."

    conn = db_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        conn.start_transaction()

        total_belanja = 0
        detail_valid = []

        for item in keranjang:
            item_id = item["item_id"]
            qty = item["qty"]

            if qty <= 0:
                conn.rollback()
                return False, "Jumlah beli setiap barang harus lebih dari 0."

            cursor.execute(
                "SELECT id, name, price, stock FROM items WHERE id = %s FOR UPDATE",
                (item_id,),
            )
            barang = cursor.fetchone()

            if barang is None:
                conn.rollback()
                return False, f"Barang dengan ID {item_id} tidak ditemukan."

            if barang["stock"] < qty:
                conn.rollback()
                return (
                    False,
                    f"Stok '{barang['name']}' tidak cukup! Tersisa: {barang['stock']}.",
                )

            subtotal = barang["price"] * qty
            total_belanja += subtotal
            detail_valid.append(
                {
                    "item_id": item_id,
                    "qty": qty,
                    "unit_price": barang["price"],
                    "subtotal": subtotal,
                }
            )

        suffix = uuid.uuid4().hex[:4].upper()
        kode_nota = f"INV-{datetime.now().strftime('%Y%m%d%H%M%S')}-{suffix}"

        cursor.execute(
            "INSERT INTO transactions (invoice_code, total_amount) VALUES (%s, %s)",
            (kode_nota, total_belanja),
        )
        transaction_id = cursor.lastrowid

        for d in detail_valid:
            cursor.execute(
                """
                INSERT INTO transaction_details 
                    (transaction_id, item_id, qty, unit_price, subtotal)
                VALUES (%s, %s, %s, %s, %s)
                """,
                (
                    transaction_id,
                    d["item_id"],
                    d["qty"],
                    d["unit_price"],
                    d["subtotal"],
                ),
            )
            cursor.execute(
                "UPDATE items SET stock = stock - %s WHERE id = %s",
                (d["qty"], d["item_id"]),
            )

        conn.commit()
        return True, f"Transaksi berhasil! Nota: {kode_nota}, Total: Rp{total_belanja}"

    except mysql.connector.Error as err:
        conn.rollback()
        return False, f"Terjadi kesalahan database: {err}"
    finally:
        cursor.close()
        conn.close()


def lihat_riwayat_transaksi():
    conn = db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(
        """
        SELECT t.invoice_code, t.created_at, t.total_amount,
               i.name AS item_name, td.qty, td.unit_price, td.subtotal
        FROM transactions t
        JOIN transaction_details td ON t.id = td.transaction_id
        JOIN items i ON td.item_id = i.id
        ORDER BY t.id DESC, td.id ASC
        """
    )
    hasil = cursor.fetchall()
    cursor.close()
    conn.close()
    return hasil