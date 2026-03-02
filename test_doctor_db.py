from app.agents.doctor_graph_clean import build_doctor_graph

graph = build_doctor_graph()

data = {
    "patient_id": "MV-101",
    "allergies": ["penicillin"],
    "medicine": "Azithromycin",
    "diagnosis": "Throat Infection",
    "total": 2000,
    "insurance": {"coverage_percent": 70, "max_amount": 1200}
}

print(graph.invoke(data))
