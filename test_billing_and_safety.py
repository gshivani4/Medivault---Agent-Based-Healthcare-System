from app.tools.billing_tools import calculate_bill
from app.agents.safety_agent import check_allergy

# ---------------- Billing Test ----------------
insurance = {
    "coverage_percent": 70,
    "max_amount": 1200
}
total_bill = 2000

bill = calculate_bill(total_bill, insurance)
print("BILL RESULT:")
print(bill)

# ---------------- Safety Test ----------------
allergies = ["penicillin"]
medicine = "Amoxicillin Syrup"

safe, message = check_allergy(allergies, medicine)
print("\nSAFETY CHECK:")
print("Safe:", safe)
print("Message:", message)
