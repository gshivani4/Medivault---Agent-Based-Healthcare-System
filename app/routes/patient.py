from fastapi import APIRouter, Depends, HTTPException
from app.auth import verify_token
from app.db import get_patient_dashboard

router = APIRouter(prefix="/patient", tags=["Patient"])

@router.get("/{patient_id}")
def patient_dashboard(patient_id: str, user=Depends(verify_token)):
    if user["role"] != "patient":
        raise HTTPException(status_code=403, detail="Patient access only")

    if user["patient_id"] != patient_id:
        raise HTTPException(status_code=403, detail="You can only access your own data")

    return get_patient_dashboard(patient_id)
