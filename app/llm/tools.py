import requests
from app.db import get_patient_dashboard

BASE_URL = "http://127.0.0.1:8000"

PATIENT_TOKEN = "patient-token-401"
DOCTOR_TOKEN = "doctor-token-123"


def get_headers(role: str):
    if role == "doctor":
        token = DOCTOR_TOKEN
    else:
        token = PATIENT_TOKEN

    return {
        "Authorization": f"Bearer {token}",
        "Accept": "application/json"
    }


def get_patient_dashboard(patient_id: str, role: str):
    url = f"{BASE_URL}/patient/{patient_id}"
    headers = get_headers(role)

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        return response.json()

    if response.status_code == 403:
        raise Exception("Access restricted. You are not allowed to view other patient data.")

    if response.status_code == 404:
        raise Exception("Patient not found.")

    raise Exception(f"API Error {response.status_code}: {response.text}")


def get_visit_info(patient_id: str, role: str):
    url = f"{BASE_URL}/visit/{patient_id}"
    headers = get_headers(role)

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        return response.json()

    if response.status_code == 403:
        raise Exception("Access restricted. You are not allowed to view other patient data.")

    if response.status_code == 404:
        raise Exception("Patient not found.")

    raise Exception(f"API Error {response.status_code}: {response.text}")
