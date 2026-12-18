from db import db_connection


def seed_database():
    conn = db_connection()
    cursor = conn.cursor()

    try:
        # 1. Buat tabel jika belum ada
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS categories (
                id INT AUTO_INCREMENT PRIMARY KEY,
                code VARCHAR(20) NOT NULL UNIQUE,
                name VARCHAR(100) NOT NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS items (
                id INT AUTO_INCREMENT PRIMARY KEY,
                sku VARCHAR(30) NOT NULL UNIQUE,
                category_id INT NOT NULL,
                name VARCHAR(120) NOT NULL,
                price INT NOT NULL CHECK (price > 0),
                stock INT NOT NULL DEFAULT 0 CHECK (stock >= 0),
                CONSTRAINT fk_items_category
                    FOREIGN KEY (category_id) REFERENCES categories(id)
                    ON UPDATE CASCADE
                    ON DELETE RESTRICT
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INT AUTO_INCREMENT PRIMARY KEY,
                invoice_code VARCHAR(35) NOT NULL UNIQUE,
                total_amount INT NOT NULL DEFAULT 0,
                created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS transaction_details (
                id INT AUTO_INCREMENT PRIMARY KEY,
                transaction_id INT NOT NULL,
                item_id INT NOT NULL,
                qty INT NOT NULL CHECK (qty > 0),
                unit_price INT NOT NULL,
                subtotal INT NOT NULL,
                CONSTRAINT fk_details_transaction
                    FOREIGN KEY (transaction_id) REFERENCES transactions(id)
                    ON UPDATE CASCADE
                    ON DELETE CASCADE,
                CONSTRAINT fk_details_item
                    FOREIGN KEY (item_id) REFERENCES items(id)
                    ON UPDATE CASCADE
                    ON DELETE RESTRICT
            )
        """)

        # 2. Seed 10 Data Kategori
        categories_data = [
            ('CAT-ALT', 'Alat Tulis'),
            ('CAT-KRT', 'Kertas & Buku'),
            ('CAT-PGL', 'Penggaris & Geometri'),
            ('CAT-PRK', 'Perekat & Lem'),
            ('CAT-PNJ', 'Penjepit & Arsip'),
            ('CAT-WRN', 'Alat Mewarnai'),
            ('CAT-KNT', 'Perlengkapan Kantor'),
            ('CAT-PRT', 'Tinta & Printer'),
            ('CAT-MJA', 'Aksesoris Meja'),
            ('CAT-PBL', 'Papan Tulis & Spidol'),
        ]
        cursor.executemany(
            "INSERT IGNORE INTO categories (code, name) VALUES (%s, %s)",
            categories_data,
        )

        # 3. Seed 10 Data Barang ATK
        items_data = [
            ('ALT-001', 1, 'Pulpen Standard AE7 Hitam', 3000, 120),
            ('ALT-002', 1, 'Pensil Faber-Castell 2B', 4500, 85),
            ('KRT-001', 2, 'Buku Tulis Sinar Dunia 58 Lembar', 5500, 60),
            ('KRT-002', 2, 'Kertas HVS A4 80gsm (1 Rim)', 52000, 25),
            ('PGL-001', 3, 'Penggaris Besi 30 cm', 7000, 40),
            ('PRK-001', 4, 'Lem Kertas Stick Joyko 15g', 6000, 35),
            ('PNJ-001', 5, 'Map Plastik Kancing Folio', 4000, 90),
            ('WRN-001', 6, 'Spidol Warna Snowman 12 Warna', 18000, 15),
            ('KNT-001', 7, 'Stapler Joyko HD-10 + Isi', 14000, 4),
            ('PBL-001', 10, 'Spidol Whiteboard Snowman Hitam', 8500, 3),
        ]
        cursor.executemany(
            """
            INSERT IGNORE INTO items (sku, category_id, name, price, stock)
            VALUES (%s, %s, %s, %s, %s)
            """,
            items_data,
        )

        # 4. Seed 10 Header Transaksi
        transactions_data = [
            ('INV-20261210091501-A1B2', 15000, '2026-12-10 09:15:01'),
            ('INV-20261210102214-C3D4', 52000, '2026-12-10 10:22:14'),
            ('INV-20261211110530-E5F6', 23000, '2026-12-11 11:05:30'),
            ('INV-20261211144012-G7H8', 18000, '2026-12-11 14:40:12'),
            ('INV-20261212085545-I9J0', 28000, '2026-12-12 08:55:45'),
            ('INV-20261212161020-K1L2', 17000, '2026-12-12 16:10:20'),
            ('INV-20261213101500-M3N4', 12000, '2026-12-13 10:15:00'),
            ('INV-20261214132010-O5P6', 36000, '2026-12-14 13:20:10'),
            ('INV-20261215094533-Q7R8', 22000, '2026-12-15 09:45:33'),
            ('INV-20261216083019-S9T0', 25500, '2026-12-16 08:30:19'),
        ]
        cursor.executemany(
            """
            INSERT IGNORE INTO transactions (invoice_code, total_amount, created_at)
            VALUES (%s, %s, %s)
            """,
            transactions_data,
        )

        # 5. Seed Rincian Transaksi (hanya jika masih kosong)
        cursor.execute("SELECT COUNT(*) FROM transaction_details")
        if cursor.fetchone()[0] == 0:
            details_data = [
                (1, 1, 2, 3000, 6000),
                (1, 2, 2, 4500, 9000),
                (2, 4, 1, 52000, 52000),
                (3, 3, 2, 5500, 11000),
                (3, 6, 2, 6000, 12000),
                (4, 8, 1, 18000, 18000),
                (5, 9, 2, 14000, 28000),
                (6, 10, 2, 8500, 17000),
                (7, 7, 3, 4000, 12000),
                (8, 8, 2, 18000, 36000),
                (9, 3, 4, 5500, 22000),
                (10, 10, 3, 8500, 25500),
            ]
            cursor.executemany(
                """
                INSERT INTO transaction_details
                    (transaction_id, item_id, qty, unit_price, subtotal)
                VALUES (%s, %s, %s, %s, %s)
                """,
                details_data,
            )

        conn.commit()
        print("Seeding database selesai! Semua tabel dan data sampel siap digunakan.")

    except Exception as e:
        conn.rollback()
        print(f"Gagal melakukan seeding: {e}")
    finally:
        cursor.close()
        conn.close()


if __name__ == "__main__":
    seed_database()