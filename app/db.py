

import sqlite3
from datetime import datetime
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "..", "medivault.db")

print("DB FILE USED:", os.path.abspath(DB_PATH))


def get_connection():
    return sqlite3.connect(DB_PATH, check_same_thread=False)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    # Patients
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS patients (
        patient_id TEXT PRIMARY KEY,
        name TEXT
    )
    """)

    # Visits
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS visits (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_id TEXT,
        diagnosis TEXT,
        medicine TEXT,
        timestamp TEXT
    )
    """)

    # Billing
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS billing (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_id TEXT,
        total INTEGER,
        insurance_limit INTEGER,
        insurance_used INTEGER,
        patient_pays INTEGER,
        status TEXT,
        timestamp TEXT
    )
    """)

    conn.commit()
    conn.close()


# -----------------------
# Insert functions
# -----------------------

def insert_patient(patient_id, name="Unknown"):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT OR IGNORE INTO patients (patient_id, name) VALUES (?, ?)",
        (patient_id, name)
    )
    conn.commit()
    conn.close()


def insert_visit(patient_id, diagnosis, medicine):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO visits (patient_id, diagnosis, medicine, timestamp)
    VALUES (?, ?, ?, ?)
    """, (patient_id, diagnosis, medicine, datetime.utcnow().isoformat()))
    conn.commit()
    conn.close()


def insert_billing(patient_id, total, insurance_limit, insurance_used, patient_pays, status="PENDING"):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO billing (patient_id, total, insurance_limit, insurance_used, patient_pays, status, timestamp)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        patient_id,
        total,
        insurance_limit,
        insurance_used,
        patient_pays,
        status,
        datetime.utcnow().isoformat()
    ))
    conn.commit()
    conn.close()


# -----------------------
# Fetch patient dashboard
# -----------------------

def get_patient_dashboard(patient_id):
    conn = get_connection()
    cursor = conn.cursor()

    # Check patient exists
    cursor.execute("SELECT patient_id FROM patients WHERE patient_id = ?", (patient_id,))
    exists = cursor.fetchone()
    if not exists:
        conn.close()
        return None  # Patient does not exist

    # Latest visit
    cursor.execute("""
    SELECT diagnosis, medicine, timestamp
    FROM visits
    WHERE patient_id = ?
    ORDER BY timestamp DESC
    LIMIT 1
    """, (patient_id,))
    visit_row = cursor.fetchone()

    if visit_row:
        visit_data = {
            "diagnosis": visit_row[0],
            "medicine": visit_row[1],
            "timestamp": visit_row[2]
        }
    else:
        visit_data = None

    # Latest billing
    cursor.execute("""
    SELECT total, insurance_limit, insurance_used, patient_pays, status, timestamp
    FROM billing
    WHERE patient_id = ?
    ORDER BY timestamp DESC
    LIMIT 1
    """, (patient_id,))
    bill_row = cursor.fetchone()

    if bill_row:
        total, insurance_limit, insurance_used, patient_pays, status, ts = bill_row
        insurance_remaining = insurance_limit - insurance_used if insurance_limit is not None and insurance_used is not None else None
    else:
        total = insurance_limit = insurance_used = patient_pays = insurance_remaining = status = ts = None

    conn.close()

    return {
        "patient_id": patient_id,
        "visit": visit_data,
        "billing": {
            "total": total,
            "insurance": {
                "limit": insurance_limit,
                "used": insurance_used,
                "remaining": insurance_remaining
            },
            "patient_pays": patient_pays,
            "status": status,
            "timestamp": ts
        }
    }
