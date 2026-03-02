from fastapi import FastAPI
from app.routes.doctor import router as doctor_router
from app.routes.agent import router as agent_router
from app.routes.patient import router as patient_router

app = FastAPI(title="MediVault API")

@app.get("/")
def root():
    return {"status": "MediVault API running"}

app.include_router(doctor_router)
app.include_router(patient_router)
app.include_router(agent_router)

