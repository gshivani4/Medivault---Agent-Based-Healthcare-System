from langgraph.graph import StateGraph, END
from typing import TypedDict, Dict

from app.db import insert_patient, insert_visit, insert_billing


# -------------------- STATE --------------------

class DoctorState(TypedDict):
    patient_id: str
    diagnosis: str
    medicine: str
    total: float
    insurance: Dict


# -------------------- BILLING NODE --------------------

def billing_node(state: DoctorState):
    patient_id = state["patient_id"]
    diagnosis = state["diagnosis"]
    medicine = state["medicine"]
    total = state["total"]

    coverage = state["insurance"]["coverage_percent"]
    max_amount = state["insurance"]["max_amount"]

    # Insurance calculation
    insurance_paid = min((coverage / 100) * total, max_amount)
    insurance_used = insurance_paid
    insurance_limit = max_amount
    patient_pays = total - insurance_paid

    # Store in DB
    insert_patient(patient_id)
    insert_visit(patient_id, diagnosis, medicine)
    insert_billing(
        patient_id,
        total,
        insurance_limit,
        insurance_used,
        insurance_paid,
        patient_pays
    )

    state["billing"] = {
        "total": total,
        "insurance": {
            "limit": insurance_limit,
            "used": insurance_used,
            "remaining": insurance_limit - insurance_used
        },
        "insurance_paid": insurance_paid,
        "patient_pays": patient_pays,
        "status": "PENDING"
    }

    return state


# -------------------- GRAPH BUILDER --------------------

def build_doctor_graph():
    graph = StateGraph(DoctorState)

    graph.add_node("billing", billing_node)

    graph.set_entry_point("billing")
    graph.add_edge("billing", END)

    return graph.compile()
