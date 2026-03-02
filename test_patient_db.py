from app.agents.patient_graph import build_patient_graph

graph = build_patient_graph()

result = graph.invoke({
    "patient_id": "MV-101"
})

print(result)
