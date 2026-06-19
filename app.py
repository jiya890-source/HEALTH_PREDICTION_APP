import streamlit as st
import pandas as pd
from datetime import date

from database import (
    create_table,
    add_patient,
    view_patients,
    delete_patient,
    update_patient
)

from predictor import predict_health

create_table()

st.title("🩺 Health Prediction Application")

st.subheader("Patient Information")

name = st.text_input("Full Name")

dob = st.date_input(
    "Date of Birth",
    value=date(2005, 8, 9),
    min_value=date(1950, 1, 1),
    max_value=date.today()
)

email = st.text_input("Email Address")

glucose = st.number_input("Glucose", min_value=0.0)
haemoglobin = st.number_input("Haemoglobin", min_value=0.0)
cholesterol = st.number_input("Cholesterol", min_value=0.0)

if st.button("Save Patient"):

    if not name:
        st.error("Full Name is required")

    elif "@" not in email:
        st.error("Enter a valid email address")

    else:

        remarks = predict_health(
            glucose,
            haemoglobin,
            cholesterol
        )

        add_patient(
            (
                name,
                str(dob),
                email,
                glucose,
                haemoglobin,
                cholesterol,
                remarks
            )
        )

        st.success("Patient Saved Successfully")
        st.write("AI Remark:", remarks)

st.subheader("Patient Records")

records = view_patients()

if records:

    df = pd.DataFrame(
        records,
        columns=[
            "ID",
            "Full Name",
            "DOB",
            "Email",
            "Glucose",
            "Haemoglobin",
            "Cholesterol",
            "Remarks"
        ]
    )

    st.dataframe(df, use_container_width=True)

    patient_id = st.number_input(
        "Enter Patient ID to Delete",
        min_value=1,
        step=1
    )

    if st.button("Delete Patient"):
        delete_patient(patient_id)
        st.success("Patient Deleted Successfully")

st.subheader("Update Patient")

update_id = st.number_input(
    "Enter Patient ID to Update",
    min_value=1,
    step=1,
    key="update_id"
)

new_glucose = st.number_input(
    "New Glucose",
    min_value=0.0,
    key="new_glucose"
)

new_haemoglobin = st.number_input(
    "New Haemoglobin",
    min_value=0.0,
    key="new_haemoglobin"
)

new_cholesterol = st.number_input(
    "New Cholesterol",
    min_value=0.0,
    key="new_cholesterol"
)

if st.button("Update Patient"):

    new_remarks = predict_health(
        new_glucose,
        new_haemoglobin,
        new_cholesterol
    )

    update_patient(
        update_id,
        new_glucose,
        new_haemoglobin,
        new_cholesterol,
        new_remarks
    )

    st.success("Patient Updated Successfully")