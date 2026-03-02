from app.agents.patient_graph import build_patient_graph

graph = build_patient_graph()

sample_state = {
    "patient_id": "MV-123",
    "medicine": "Azithromycin",
    "diagnosis": "Acute throat infection",
    "insurance": {
        "coverage_percent": 70,
        "max_amount": 1200
    },
    "bill": {
        "total": 2000,
        "insurance_paid": 1200,
        "patient_pays": 800,
        "status": "Pending"
    }
}

print(graph.invoke(sample_state))
