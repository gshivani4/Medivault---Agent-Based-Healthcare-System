from app.agents.safety_agent import check_allergy
from app.tools.billing_tools import calculate_bill

def doctor_pipeline(state):
    # Safety Agent
    allergies = state.get("allergies", [])
    medicine = state.get("medicine", "")

    safe, msg = check_allergy(allergies, medicine)
    if not safe:
        state["blocked"] = True
        state["response"] = msg
        return state

    # Billing Agent
    total = state.get("total")
    insurance = state.get("insurance")

    if not total or not insurance:
        state["blocked"] = True
        state["response"] = "❌ Missing billing information"
        return state

    bill = calculate_bill(total, insurance)
    state["bill"] = bill
    state["response"] = "✅ Prescription safe. Bill generated successfully."
    state["blocked"] = False

    return state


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

print(doctor_pipeline(data_unsafe))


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

print(doctor_pipeline(data_safe))
