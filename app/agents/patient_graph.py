from langgraph.graph import StateGraph, END
from app.db import get_latest_visit, get_latest_billing

def patient_view_node(state: dict):
    patient_id = state["patient_id"]

    visit = get_latest_visit(patient_id)
    billing = get_latest_billing(patient_id)

    if not visit or not billing:
        return {
            "patient_id": patient_id,
            "message": "No medical or billing records found."
        }

    dashboard = {
        "patient_id": patient_id,
        "diagnosis": visit["diagnosis"],
        "medicine": visit["medicine"],
        "last_visit": visit["timestamp"],
        "billing": {
            "total": billing["total"],
            "insurance_paid": billing["insurance_paid"],
            "patient_pays": billing["patient_pays"],
            "status": billing["status"]
        }
    }

    return dashboard


def build_patient_graph():
    graph = StateGraph(dict)

    graph.add_node("patient_view", patient_view_node)
    graph.set_entry_point("patient_view")
    graph.add_edge("patient_view", END)

    return graph.compile()
