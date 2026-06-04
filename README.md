# Health Prediction Platform

## Overview

Health Prediction Platform is an AI-powered healthcare application that enables users to manage patient records and predict potential health risks based on blood test parameters.

The application uses a Machine Learning model (Random Forest) to predict health risks and a Hugging Face LLM to generate patient-friendly healthcare remarks.

---

## Features

* Create Patient Records
* View All Patients
* View Individual Patient Details
* Update Patient Records
* Delete Patient Records
* AI-Powered Health Risk Prediction
* Patient-Friendly Health Remarks
* Healthcare Analytics Dashboard
* Input Validation
* SQLite Database Storage

---

## Technology Stack

* Frontend: Streamlit
* Backend: FastAPI
* Database: SQLite
* Machine Learning: Scikit-learn (Random Forest)
* Generative AI: Google Flan T5
* Data Processing: Pandas

---

## Running the Application

### Start Backend

```bash
python -m uvicorn main:app --reload
```

### Start Frontend

```bash
streamlit run frontend.py
```

---

## API Endpoints

```http
POST    /patients
GET     /patients
GET     /patients/{patient_id}
PUT     /patients/{patient_id}
DELETE  /patients/{patient_id}
```

---

## AI Workflow

```text
Patient Data
      ↓
Random Forest Model
      ↓
Health Risk Prediction
      ↓
Hugging Face LLM
      ↓
Patient-Friendly Summary
      ↓
SQLite Database
```

---

## Author

**Rakshita Singh**
LinkedIn: https://www.linkedin.com/in/rakshita-singh-ai
