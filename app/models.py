from sqlalchemy import Column, String, Integer, Float, ForeignKey
from .db import Base
import uuid

class Patient(Base):
    __tablename__ = "patients"
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String)

class Insurance(Base):
    __tablename__ = "insurance"
    patient_id = Column(String, ForeignKey("patients.id"), primary_key=True)
    provider = Column(String)
    coverage_percent = Column(Integer)
    max_amount = Column(Float)

class Payment(Base):
    __tablename__ = "payments"
    patient_id = Column(String, ForeignKey("patients.id"), primary_key=True)
    total = Column(Float)
    insurance_paid = Column(Float)
    patient_pays = Column(Float)
    status = Column(String)
