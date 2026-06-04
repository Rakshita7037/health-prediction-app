import streamlit as st
import requests
import pandas as pd
from datetime import date

BASE_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="MIRA Health Prediction",
    page_icon="🏥",
    layout="wide"
)

st.markdown("""
<style>

/* Background */
.stApp {
    background-color: #F4F7FC;
}

/* Header */
.main-title {
    font-size: 40px;
    font-weight: 700;
    color: #1E3A8A;
}

.sub-title {
    font-size: 16px;
    color: #64748B;
}

/* KPI Cards */
.metric-card {
    background: linear-gradient(
        135deg,
        #2563EB,
        #3B82F6
    );
    padding: 20px;
    border-radius: 15px;
    color: white;
    text-align: center;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.12);
}

/* Content Card */
.white-card {
    background: white;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 4px 10px rgba(0,0,0,0.08);
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #1E293B;
}

section[data-testid="stSidebar"] * {
    color: white;
}

/* Buttons */
.stButton > button {
    background: #2563EB;
    color: white;
    border-radius: 10px;
    height: 45px;
    width: 100%;
    border: none;
    font-weight: 600;
}

.stButton > button:hover {
    background: #1D4ED8;
    color: white;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class='white-card'>
    <div class='main-title'>
        🏥 MIRA Health Prediction Platform
    </div>

   
        AI-Powered Patient Risk Assessment & Healthcare Analytics
    
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

menu = [
    "🏠 Dashboard",
    "➕ Add Patient",
    "👥 Patient Records",
    "🔍 Patient Details",
    "✏️ Update Patient",
    "🗑️ Delete Patient",
    "📈 Analytics"
]

choice = st.sidebar.radio(
    "Navigation",
    menu
)

response = requests.get(
    f"{BASE_URL}/patients"
)

patients = []

if response.status_code == 200:
    patients = response.json()

total_patients = len(patients)

high_risk_count = 0

avg_glucose = 0

if total_patients:

    avg_glucose = round(
        sum(
            p["glucose"]
            for p in patients
        ) / total_patients,
        2
    )

    high_risk_count = sum(
        1
        for p in patients
        if "normal" not in p["remarks"].lower()
    )

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.markdown(f"""
    <div class='metric-card'>
        <h2>{total_patients}</h2>
        <p>Total Patients</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class='metric-card'>
        <h2>{high_risk_count}</h2>
        <p>High Risk Cases</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class='metric-card'>
        <h2>{avg_glucose}</h2>
        <p>Avg Glucose</p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class='metric-card'>
        <h3>Random Forest</h3>
        <p>ML Model</p>
    </div>
    """, unsafe_allow_html=True)

with col5:
    st.markdown("""
    <div class='metric-card'>
        <h3>Flan T5 Large</h3>
        <p>LLM Model</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)


if choice == "➕ Add Patient":

    st.markdown(
        "<div class='white-card'>",
        unsafe_allow_html=True
    )

    st.subheader("Add New Patient")

    col1, col2 = st.columns(2)

    with col1:

        full_name = st.text_input(
            "Full Name"
        )

        dob = st.date_input(
            "Date of Birth",
            max_value=date.today()
        )

        email = st.text_input(
            "Email Address"
        )

    with col2:

        glucose = st.number_input(
            "Glucose",
            min_value=0.0
        )

        haemoglobin = st.number_input(
            "Haemoglobin",
            min_value=0.0
        )

        cholesterol = st.number_input(
            "Cholesterol",
            min_value=0.0
        )

    if st.button("Submit Patient"):

        payload = {
            "full_name": full_name,
            "dob": str(dob),
            "email": email,
            "glucose": glucose,
            "haemoglobin": haemoglobin,
            "cholesterol": cholesterol
        }

        response = requests.post(
            f"{BASE_URL}/patients",
            json=payload
        )

        if response.status_code == 200:

            result = response.json()

            st.success(
                "Patient Added Successfully"
            )

            st.info(
                result["remarks"]
            )

        else:

            st.error(
                response.json()["detail"]
            )

    st.markdown(
        "</div>",
        unsafe_allow_html=True
    )

# patient record page
elif choice == "👥 Patient Records":

    st.subheader("Patient Records")

    response = requests.get(
        f"{BASE_URL}/patients"
    )

    if response.status_code == 200:

        df = pd.DataFrame(
            response.json()
        )

        search = st.text_input(
            "Search Patient"
        )

        if search:

            df = df[
                df["full_name"]
                .str.contains(
                    search,
                    case=False
                )
            ]

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )
elif choice == "📈 Analytics":

    st.subheader(
        "Healthcare Analytics"
    )

    response = requests.get(
        f"{BASE_URL}/patients"
    )

    if response.status_code == 200:

        df = pd.DataFrame(
            response.json()
        )

        col1, col2 = st.columns(2)

        with col1:

            st.markdown(
                "### Glucose Distribution"
            )

            st.bar_chart(
                df["glucose"]
            )

        with col2:

            st.markdown(
                "### Cholesterol Distribution"
            )

            st.bar_chart(
                df["cholesterol"]
            )

        st.markdown(
            "### Health Risk Distribution"
        )

        risk_count = (
            df["remarks"]
            .value_counts()
        )

        st.bar_chart(
            risk_count
        )

elif choice == "🔍 Patient Details":

    st.subheader("Patient Details")

    response = requests.get(
        f"{BASE_URL}/patients"
    )

    if response.status_code == 200:

        patients = response.json()

        if patients:

            patient_options = {
                f"{p['id']} - {p['full_name']}": p["id"]
                for p in patients
            }

            selected_patient = st.selectbox(
                "Select Patient",
                list(patient_options.keys())
            )

            patient_id = patient_options[selected_patient]

            detail_response = requests.get(
                f"{BASE_URL}/patients/{patient_id}"
            )

            if detail_response.status_code == 200:

                patient = detail_response.json()

                col1, col2 = st.columns(2)

                with col1:
                    st.metric(
                        "Patient ID",
                        patient["id"]
                    )

                    st.metric(
                        "Glucose",
                        patient["glucose"]
                    )

                    st.metric(
                        "Haemoglobin",
                        patient["haemoglobin"]
                    )

                with col2:
                    st.metric(
                        "Cholesterol",
                        patient["cholesterol"]
                    )

                    st.metric(
                        "Email",
                        patient["email"]
                    )

                st.markdown("### AI Health Assessment")

                st.success(
                    patient["remarks"]
                )

elif choice == "✏️ Update Patient":

    st.subheader("Update Patient")

    response = requests.get(
        f"{BASE_URL}/patients"
    )

    if response.status_code == 200:

        patients = response.json()

        if patients:

            patient_options = {
                f"{p['id']} - {p['full_name']}": p
                for p in patients
            }

            selected_patient = st.selectbox(
                "Select Patient",
                list(patient_options.keys())
            )

            patient = patient_options[selected_patient]

            col1, col2 = st.columns(2)

            with col1:

                full_name = st.text_input(
                    "Full Name",
                    value=patient["full_name"]
                )

                dob = st.text_input(
                    "DOB",
                    value=patient["dob"]
                )

                email = st.text_input(
                    "Email",
                    value=patient["email"]
                )

            with col2:

                glucose = st.number_input(
                    "Glucose",
                    value=float(patient["glucose"])
                )

                haemoglobin = st.number_input(
                    "Haemoglobin",
                    value=float(patient["haemoglobin"])
                )

                cholesterol = st.number_input(
                    "Cholesterol",
                    value=float(patient["cholesterol"])
                )

            if st.button("Update Patient"):

                payload = {
                    "full_name": full_name,
                    "dob": dob,
                    "email": email,
                    "glucose": glucose,
                    "haemoglobin": haemoglobin,
                    "cholesterol": cholesterol
                }

                update_response = requests.put(
                    f"{BASE_URL}/patients/{patient['id']}",
                    json=payload
                )

                if update_response.status_code == 200:

                    st.success(
                        "Patient Updated Successfully"
                    )

                    st.info(
                        update_response.json()["remarks"]
                    )

                else:

                    st.error(
                        "Failed to update patient"
                    )

elif choice == "🗑️ Delete Patient":

    st.subheader("Delete Patient")

    response = requests.get(
        f"{BASE_URL}/patients"
    )

    if response.status_code == 200:

        patients = response.json()

        if patients:

            patient_options = {
                f"{p['id']} - {p['full_name']}": p
                for p in patients
            }

            selected_patient = st.selectbox(
                "Select Patient",
                list(patient_options.keys())
            )

            patient = patient_options[selected_patient]

            st.warning(
                f"""
                You are about to delete:

                {patient['full_name']}

                This action cannot be undone.
                """
            )

            confirm = st.checkbox(
                "I understand this action is permanent"
            )

            if confirm:

                if st.button("Delete Patient"):

                    delete_response = requests.delete(
                        f"{BASE_URL}/patients/{patient['id']}"
                    )

                    if delete_response.status_code == 200:

                        st.success(
                            "Patient Deleted Successfully"
                        )

                        st.rerun()

                    else:

                        st.error(
                            "Delete operation failed"
                        )