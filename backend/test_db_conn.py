# test_db_conn.py
import os
from dotenv import load_dotenv
import mysql.connector
from mysql.connector import Error

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))   # FIXED

HOST = os.getenv("DB_HOST")
PORT = int(os.getenv("DB_PORT") or 3306)
USER = os.getenv("DB_USER")
PASSWORD = os.getenv("DB_PASSWORD")
DB = os.getenv("DB_NAME")

try:
    conn = mysql.connector.connect(
        host=HOST,
        port=PORT,
        user=USER,
        password=PASSWORD,
        database=DB,
        connection_timeout=5
    )
    print("Connected OK to", HOST, ":", PORT)
    conn.close()
except Error as e:
    print("Connection error:", repr(e))

