def check_allergy(allergies, medicine):
    """
    allergies: list like ["penicillin", "peanuts"]
    medicine: string like "Amoxicillin Syrup"
    """

    for allergy in allergies:
        if allergy.lower() in medicine.lower():
            return False, f"❌ Unsafe prescription: Patient is allergic to {allergy}"

    # Special rule: Penicillin allergy blocks Amoxicillin
    if "penicillin" in [a.lower() for a in allergies] and "amoxicillin" in medicine.lower():
        return False, "❌ Unsafe prescription: Amoxicillin is a penicillin-class drug"

    return True, None
