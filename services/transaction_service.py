from datetime import datetime
import uuid
from db import db_connection
import mysql.connector


# modul ini menangani transaksi belanja dan riwayatnya.
# proses pembelian memakai transaksi database agar stok dan catatan penjualan berhasil disimpan bersama atau dibatalkan bersama.
def buat_transaksi(keranjang):
    """
    Parameter keranjang berupa list of dict:
    [{"item_id": 1, "qty": 2}, {"item_id": 3, "qty": 1}]
    """
    if not keranjang:
        return False, "Keranjang belanja tidak boleh kosong."

    # cursor berbentuk dictionary supaya nilai kolom bisa diakses dengan nama kolom.
    conn = db_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        # Mulai transaksi database secara eksplisit
        conn.start_transaction()

        total_belanja = 0
        detail_valid = []

        # 1. Validasi semua barang dan kunci baris stok (FOR UPDATE)
        for item in keranjang:
            item_id = item["item_id"]
            qty = item["qty"]

            # jumlah pembelian harus positif sebelum data stok diperiksa.
            if qty <= 0:
                conn.rollback()
                return False, "Jumlah beli setiap barang harus lebih dari 0."

            cursor.execute(
                "SELECT id, name, price, stock FROM items WHERE id = %s FOR UPDATE",
                (item_id,),
            )
            barang = cursor.fetchone()

            # hentikan transaksi jika barang tidak ada atau stoknya tidak mencukupi.
            if barang is None:
                conn.rollback()
                return False, f"Barang dengan ID {item_id} tidak ditemukan."

            if barang["stock"] < qty:
                conn.rollback()
                return (
                    False,
                    f"Stok '{barang['name']}' tidak cukup! Tersisa: {barang['stock']}.",
                )

            # hitung subtotal per barang dan kumpulkan data yang lolos validasi.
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

        # 2. Buat Header Nota dengan akhiran acak agar anti-bentrok
        suffix = uuid.uuid4().hex[:4].upper()
        kode_nota = f"INV-{datetime.now().strftime('%Y%m%d%H%M%S')}-{suffix}"

        cursor.execute(
            "INSERT INTO transactions (invoice_code, total_amount) VALUES (%s, %s)",
            (kode_nota, total_belanja),
        )
        # id yang baru dibuat dipakai untuk menghubungkan semua rincian pembelian.
        transaction_id = cursor.lastrowid

        # 3. Simpan rincian barang & kurangi stok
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
            # stok dikurangi setelah rincian barang masuk ke nota.
            cursor.execute(
                "UPDATE items SET stock = stock - %s WHERE id = %s",
                (d["qty"], d["item_id"]),
            )

        # commit mengesahkan seluruh perubahan jika semua langkah berhasil.
        conn.commit()
        return True, f"Transaksi berhasil! Nota: {kode_nota}, Total: Rp{total_belanja}"

    except mysql.connector.Error as err:
        # rollback membatalkan perubahan jika database mengalami kesalahan.
        conn.rollback()
        return False, f"Terjadi kesalahan database: {err}"
    finally:
        # sumber daya ditutup baik transaksi berhasil maupun gagal.
        cursor.close()
        conn.close()


def lihat_riwayat_transaksi():
    # ambil nota beserta rincian barang; satu nota dapat muncul pada beberapa baris.
    conn = db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(
        """
        -- JOIN menghubungkan nota, detail pembelian, dan nama barangnya.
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