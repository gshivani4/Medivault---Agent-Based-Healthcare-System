import app.agents.doctor_graph as dg

doctor_graph = dg.build_doctor_graph()

print("\n--- TEST 1: Unsafe Prescription ---")
data_unsafe = {
    "allergies": ["penicillin"],
    "medicine": "Amoxicillin Syrup",
    "total": 2000,
    "insurance": {
        "coverage_percent": 70,
        "max_amount": 1200
    }
}

doctor_graph.invoke({"__root__": data_unsafe})
print(dg.FINAL_STATE)


print("\n--- TEST 2: Safe Prescription ---")
data_safe = {
    "allergies": ["penicillin"],
    "medicine": "Azithromycin",
    "total": 2000,
    "insurance": {
        "coverage_percent": 70,
        "max_amount": 1200
    }
}

doctor_graph.invoke({"__root__": data_safe})
print(dg.FINAL_STATE)
