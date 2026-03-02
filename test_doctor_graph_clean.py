from app.agents.doctor_graph_clean import build_doctor_graph

graph = build_doctor_graph()

print("\n--- TEST 1: Unsafe ---")
print(graph.invoke({
    "allergies": ["penicillin"],
    "medicine": "Amoxicillin Syrup",
    "total": 2000,
    "insurance": {"coverage_percent": 70, "max_amount": 1200}
}))

print("\n--- TEST 2: Safe ---")
print(graph.invoke({
    "allergies": ["penicillin"],
    "medicine": "Azithromycin",
    "total": 2000,
    "insurance": {"coverage_percent": 70, "max_amount": 1200}
}))
