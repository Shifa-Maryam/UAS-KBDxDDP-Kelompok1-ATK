import mysql.connector


def db_connection():
    # fungsi ini membuka koneksi ke server mysql dengan pengaturan proyek.
    return mysql.connector.connect(
        # host adalah alamat server, sedangkan user dan password adalah akun masuk.
        host="localhost",
        user="root",
        password="",
        # database menentukan nama basis data yang dipakai aplikasi.
        database="uas_kbd_ddp_atk",
    )