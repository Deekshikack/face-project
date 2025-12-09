# backend/alter_db_add_embedding.py
import os
from dotenv import load_dotenv
import mysql.connector
from mysql.connector import Error

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))

HOST = os.getenv("DB_HOST", "localhost")
PORT = int(os.getenv("DB_PORT", "3306"))
USER = os.getenv("DB_USER")
PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME", "face_system")

try:
    conn = mysql.connector.connect(host=HOST, port=PORT, user=USER, password=PASSWORD, database=DB_NAME)
    cursor = conn.cursor()
    cursor.execute("ALTER TABLE employees ADD COLUMN IF NOT EXISTS embedding LONGTEXT;")
    print("Column `embedding` added (or already exists).")
    cursor.close()
    conn.close()
except Error as e:
    print("Error:", e)
