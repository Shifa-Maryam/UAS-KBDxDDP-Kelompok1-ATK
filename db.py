import mysql.connector


def db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="uas_kbd_ddp_atk",
    )