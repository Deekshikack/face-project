from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from db import get_connection
from utils import save_image_bytes
import os
import tempfile
from deepface import DeepFace
import numpy as np

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================
# ADD EMPLOYEE
# ============================
@app.post("/api/employees/add")
async def add_employee(
    emp_id: str = Form(...),
    name: str = Form(...),
    image: UploadFile = File(...)
):
    content = await image.read()
    saved_path = save_image_bytes(emp_id, name, content)

    try:
        rep = DeepFace.represent(
            img_path=saved_path,
            model_name="Facenet",
            detector_backend="opencv",
            enforce_detection=True
        )
        representation = rep[0]["embedding"]

    except:
        return {
            "success": False,
            "message": "Face not detected in employee image"
        }

    enc_path = saved_path.replace(".jpg", "_enc.npy")
    np.save(enc_path, np.array(representation))

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO employees (emp_id, name, image_path) VALUES (%s, %s, %s)",
        (emp_id, name, saved_path)
    )
    conn.commit()
    cursor.close()
    conn.close()

    return {
        "success": True,
        "message": "Employee Added Successfully",
        "image_path": saved_path,
        "encoding_path": enc_path
    }


# ============================
# VERIFY EMPLOYEE
# ============================
@app.post("/api/employees/verify")
async def verify_employee(
    emp_id: str = Form(...),
    live_image: UploadFile = File(...)
):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM employees WHERE emp_id = %s", (emp_id,))
    row = cursor.fetchone()
    cursor.close()
    conn.close()

    if not row:
        return {
            "success": False,
            "message": "Employee not found"
        }

    stored_image = row["image_path"]
    enc_file = stored_image.replace(".jpg", "_enc.npy")

    if not os.path.exists(enc_file):
        return {
            "success": False,
            "message": "Encoding missing. Add employee again."
        }

    stored_encoding = np.load(enc_file)

    content = await live_image.read()
    fd, temp_path = tempfile.mkstemp(suffix=".jpg")
    with os.fdopen(fd, "wb") as f:
        f.write(content)

    try:
        rep = DeepFace.represent(
            img_path=temp_path,
            model_name="Facenet",
            detector_backend="opencv",
            enforce_detection=True
        )
        live_rep = rep[0]["embedding"]

    except:
        os.remove(temp_path)
        return {
            "success": False,
            "message": "Face not detected in live image"
        }

    os.remove(temp_path)

    live_encoding = np.array(live_rep)
    distance = float(np.linalg.norm(stored_encoding - live_encoding))

    MATCH_THRESHOLD = 12

    return {
        "success": True,
        "match": distance < MATCH_THRESHOLD,
        "distance": distance
    }


# =====================================================================
# ADD THIS SMALL API SO THE DROPDOWN CAN SHOW EMPLOYEES
# =====================================================================
@app.get("/api/employees/list")
async def employee_list():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT emp_id, name FROM employees")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()

    return {
        "success": True,
        "employees": rows
    }
