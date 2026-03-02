def calculate_bill(total, insurance):
    """
    total: total hospital bill
    insurance: {
        "coverage_percent": int,
        "max_amount": float
    }
    """

    insurance_paid = min(
        total * insurance["coverage_percent"] / 100,
        insurance["max_amount"]
    )

    patient_pays = total - insurance_paid

    return {
        "total": total,
        "insurance_paid": insurance_paid,
        "patient_pays": patient_pays,
        "status": "Pending"
    }
