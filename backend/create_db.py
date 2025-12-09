
# create_db.py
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

def create_database_and_table():
    try:
        conn = mysql.connector.connect(
            host=HOST,
            port=PORT,
            user=USER,
            password=PASSWORD
        )
        conn.autocommit = True
        cursor = conn.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{DB_NAME}`;")
        print(f"Database `{DB_NAME}` ensured/created.")
        cursor.execute(f"USE `{DB_NAME}`;")
        create_table_sql = """
        CREATE TABLE IF NOT EXISTS employees (
            emp_id VARCHAR(50) PRIMARY KEY,
            name VARCHAR(150),
            image_path VARCHAR(255),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """
        cursor.execute(create_table_sql)
        print("Table `employees` ensured/created.")
        cursor.close()
        conn.close()
        return True
    except Error as e:
        print("Error creating database or table:", e)
        return False

if __name__ == "__main__":
    ok = create_database_and_table()
    if ok:
        print("Ready. You can now test connection or start backend.")
    else:
        print("Failed — check credentials and network access.")

