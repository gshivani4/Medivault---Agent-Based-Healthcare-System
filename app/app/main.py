from fastapi import FastAPI
from app.routes import doctor, patient

app = FastAPI(title="MediVault API")

app.include_router(doctor.router)
app.include_router(patient.router)

@app.get("/")
def root():
    return {"status": "MediVault API running"}
