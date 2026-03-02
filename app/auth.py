from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

security = HTTPBearer()

TOKENS = {
    "doctor-token-123": {"role": "doctor"},
    "patient-token-101": {"role": "patient", "patient_id": "MV-101"},
    "patient-token-201": {"role": "patient", "patient_id": "MV-201"},
    "patient-token-301": {"role": "patient", "patient_id": "MV-301"},
    "patient-token-401": {"role": "patient", "patient_id": "MV-401"},
    "doctor-token-123": {"role": "doctor"}
}

def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    print("====== AUTH DEBUG ======")
    print("Scheme received:", credentials.scheme)
    print("Token received :", credentials.credentials)
    print("========================")

    token = credentials.credentials

    if token not in TOKENS:
        print("❌ Token not found in TOKENS dictionary")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token"
        )

    print("✅ Token matched:", TOKENS[token])
    return TOKENS[token]
