from db import db_connection


# pola umum laporan: jalankan query baca-saja, ambil semua hasil, lalu tutup cursor dan koneksi.
# fungsi COALESCE mengganti hasil kosong bernilai NULL dengan 0 agar angka laporan mudah dibaca.
def rekap_stok_per_kategori():
    # ringkas jumlah jenis barang, jumlah stok, dan perkiraan nilai stok tiap kategori.
    conn = db_connection()
    cursor = conn.cursor(dictionary=True)
    # left join menjaga kategori tetap muncul meskipun belum memiliki barang.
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
    # hitung kuantitas dan pendapatan dari rincian transaksi untuk setiap barang.
    conn = db_connection()
    cursor = conn.cursor(dictionary=True)
    # left join membuat barang yang belum pernah terjual tetap masuk ke laporan.
    cursor.execute(
        """
        SELECT items.name,
               COALESCE(SUM(td.qty), 0) AS total_terjual,
               COALESCE(SUM(td.subtotal), 0) AS total_pendapatan
        FROM items
        LEFT JOIN transaction_details td ON items.id = td.item_id
        GROUP BY items.id, items.name
        ORDER BY total_pendapatan DESC
        """
    )
    hasil = cursor.fetchall()
    cursor.close()
    conn.close()
    return hasil


def barang_stok_menipis(batas=5):
    # cari barang dengan stok sama dengan atau di bawah batas yang diberikan.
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