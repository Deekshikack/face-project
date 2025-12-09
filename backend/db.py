# db.py
import os
from dotenv import load_dotenv
import mysql.connector
from mysql.connector import Error

# Load variables from backend/.env
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
env_path = os.path.join(BASE_DIR, ".env")
load_dotenv(env_path)

def get_connection():
    """
    Returns a mysql.connector connection or None on failure.
    """
    try:
        conn = mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            port=int(os.getenv("DB_PORT", "3306")),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )
        return conn
    except Error as e:
        print(f"[db.get_connection] Error connecting to MySQL: {e}")
        return None