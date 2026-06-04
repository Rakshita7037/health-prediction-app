from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import joblib
import pandas as pd

from database import Base, engine, get_db
from models import Patient
from schemas import PatientCreate, PatientUpdate, PatientResponse
from llm_service import generate_health_summary

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Health Prediction CRUD API")
model = joblib.load("health_prediction_model.pkl")


def generate_remarks(
    glucose: float,
    haemoglobin: float,
    cholesterol: float
) -> str:

    input_data = pd.DataFrame([{
        "glucose": glucose,
        "haemoglobin": haemoglobin,
        "cholesterol": cholesterol
    }])

    prediction = model.predict(input_data)[0]

    llm_summary = generate_health_summary(
        prediction, glucose, haemoglobin, cholesterol
    )
    return llm_summary

# 1. CREATE Patient
@app.post("/patients", response_model=PatientResponse)
def create_patient(patient: PatientCreate, db: Session = Depends(get_db)):

    existing_patient = db.query(Patient).filter(Patient.email == patient.email).first()

    if existing_patient:
        raise HTTPException(status_code=400, detail="Email already exists")

    remarks = generate_remarks(
        patient.glucose,
        patient.haemoglobin,
        patient.cholesterol
    )

    new_patient = Patient(
        full_name=patient.full_name,
        dob=patient.dob,
        email=patient.email,
        glucose=patient.glucose,
        haemoglobin=patient.haemoglobin,
        cholesterol=patient.cholesterol,
        remarks=remarks
    )

    db.add(new_patient)
    db.commit()
    db.refresh(new_patient)

    return new_patient


# 2. READ All Patients
@app.get("/patients", response_model=List[PatientResponse])
def get_all_patients(db: Session = Depends(get_db)):

    patients = db.query(Patient).all()
    return patients

# 2. READ one Patient
@app.get("/patients/{patient_id}", response_model=PatientResponse)
def get_patient(patient_id: int, db: Session = Depends(get_db)):

    patient = db.query(Patient).filter(Patient.id == patient_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    return patient


# 3. UPDATE Patient
@app.put("/patients/{patient_id}", response_model=PatientResponse)
def update_patient(
    patient_id: int,
    updated_patient: PatientUpdate,
    db: Session = Depends(get_db)
):

    patient = db.query(Patient).filter(Patient.id == patient_id).first()

    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    patient.full_name = updated_patient.full_name
    patient.dob = updated_patient.dob
    patient.email = updated_patient.email
    patient.glucose = updated_patient.glucose
    patient.haemoglobin = updated_patient.haemoglobin
    patient.cholesterol = updated_patient.cholesterol
    patient.remarks = generate_remarks(
        updated_patient.glucose,
        updated_patient.haemoglobin,
        updated_patient.cholesterol
    )

    db.commit()
    db.refresh(patient)

    return patient


# 4. DELETE Patient
@app.delete("/patients/{patient_id}")
def delete_patient(patient_id: int, db: Session = Depends(get_db)):

    patient = db.query(Patient).filter(Patient.id == patient_id).first()

    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    db.delete(patient)
    db.commit()

    return {"message": "Patient deleted successfully"}