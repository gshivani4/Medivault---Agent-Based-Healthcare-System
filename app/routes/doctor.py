from fastapi import APIRouter, Depends, HTTPException
from app.auth import verify_token
from app.agents.doctor_graph_clean import build_doctor_graph

router = APIRouter(prefix="/doctor", tags=["Doctor"])

graph = build_doctor_graph()

@router.post("/update")
def doctor_update(data: dict, user=Depends(verify_token)):
    if user["role"] != "doctor":
        raise HTTPException(status_code=403, detail="Doctor access only")

    return graph.invoke(data)
