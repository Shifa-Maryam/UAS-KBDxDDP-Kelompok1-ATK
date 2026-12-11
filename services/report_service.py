from db import db_connection


def rekap_stok_per_kategori():
    conn = db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(
        """
        SELECT categories.name AS kategori,
               COUNT(items.id) AS jumlah_jenis,
               COALESCE(SUM(items.stock), 0) AS total_stok,
               COALESCE(SUM(items.price * items.stock), 0) AS nilai_stok
        FROM categories
        LEFT JOIN items ON categories.id = items.category_id
        GROUP BY categories.id, categories.name
        ORDER BY nilai_stok DESC
        """
    )
    hasil = cursor.fetchall()
    cursor.close()
    conn.close()
    return hasil


def rekap_penjualan_barang():
    conn = db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(
        """
        SELECT items.name,
               COALESCE(SUM(transactions.qty), 0) AS total_terjual,
               COALESCE(SUM(transactions.total_price), 0) AS total_pendapatan
        FROM items
        LEFT JOIN transactions ON items.id = transactions.item_id
        GROUP BY items.id, items.name
        ORDER BY total_pendapatan DESC
        """
    )
    hasil = cursor.fetchall()
    cursor.close()
    conn.close()
    return hasil


def barang_stok_menipis(batas=5):
    conn = db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(
        """
        SELECT name, stock
        FROM items
        WHERE stock <= %s
        ORDER BY stock ASC
        """,
        (batas,),
    )
    hasil = cursor.fetchall()
    cursor.close()
    conn.close()
    return hasil