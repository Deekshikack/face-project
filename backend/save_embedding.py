import os
import numpy as np
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv
import face_recognition

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))

HOST = os.getenv("DB_HOST")
PORT = int(os.getenv("DB_PORT") or 3306)
USER = os.getenv("DB_USER")
PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")

def save_embedding(emp_id, image_path):
    try:
        # Load image
        img = face_recognition.load_image_file(image_path)

        # Detect face & encode
        encodings = face_recognition.face_encodings(img)
        if len(encodings) == 0:
            print("No face found in the image.")
            return False

        embedding = encodings[0].tolist()  # convert numpy → list → JSON

        # Save into DB
        conn = mysql.connector.connect(
            host=HOST, port=PORT, user=USER, password=PASSWORD, database=DB_NAME
        )
        cursor = conn.cursor()

        sql = "UPDATE employees SET embedding=%s WHERE emp_id=%s"
        cursor.execute(sql, (str(embedding), emp_id))
        conn.commit()

        print(f"Embedding saved for {emp_id}")
        return True

    except Error as e:
        print("DB Error:", e)
        return False

if __name__ == "__main__":
    emp = input("Enter EMP ID: ")
    img = input("Enter image path: ")
    save_embedding(emp, img)
