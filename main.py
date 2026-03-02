from fastapi import FastAPI, Depends, HTTPException
from app.agents.doctor_graph_clean import build_doctor_graph
from app.agents.patient_graph import build_patient_graph
from app.auth import verify_token

app = FastAPI(title="MediVault API")

doctor_graph = build_doctor_graph()
patient_graph = build_patient_graph()


@app.post("/doctor/update")
def doctor_update(data: dict, user=Depends(verify_token)):
    if user["role"] != "doctor":
        raise HTTPException(status_code=403, detail="Doctor access required")
    return doctor_graph.invoke(data)


@app.get("/patient/{patient_id}")
def patient_dashboard(patient_id: str, user=Depends(verify_token)):
    if user["role"] != "patient":
        raise HTTPException(status_code=403, detail="Patient access required")

    if user["patient_id"] != patient_id:
        raise HTTPException(status_code=403, detail="You can only access your own data")

    return patient_graph.invoke({"patient_id": patient_id})
