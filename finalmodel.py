# -*- coding: utf-8 -*-
"""
Final Project Loan Approval Model
"""

import streamlit as st
import pickle
import pandas as pd


# ---------------------------------------------------------
# 1. Load Model
# ---------------------------------------------------------

@st.cache_resource
def load_model():
    with open("my_model.pkl", "rb") as file:
        return pickle.load(file)


model = load_model()


# ---------------------------------------------------------
# 2. Model Columns
# ---------------------------------------------------------

model_columns = [
    'Granted_Loan_Amount',
    'FICO_score',
    'Monthly_Gross_Income',
    'Monthly_Housing_Payment',
    'Ever_Bankrupt_or_Foreclose',
    'Reason_credit_card_refinancing',
    'Reason_debt_conslidation',
    'Reason_home_improvement',
    'Reason_major_purchase',
    'Reason_other',
    'Employment_Status_part_time',
    'Employment_Status_unemployed',
    'Employment_Sector_communication_services',
    'Employment_Sector_consumer_discretionary',
    'Employment_Sector_consumer_staples',
    'Employment_Sector_energy',
    'Employment_Sector_financials',
    'Employment_Sector_health_care',
    'Employment_Sector_industrials',
    'Employment_Sector_information_technology',
    'Employment_Sector_materials',
    'Employment_Sector_real_estate',
    'Employment_Sector_utilities',
    'Lender_B',
    'Lender_C'
]


# ---------------------------------------------------------
# 3. Page Configuration
# ---------------------------------------------------------

st.set_page_config(
    page_title="Loan Approval Model",
    page_icon="🏦",
    layout="wide"
)


# ---------------------------------------------------------
# 4. Custom Styling
# ---------------------------------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #F4F6F8;
}

.main-header {
    background-color: #17324D;
    padding: 25px;
    border-radius: 12px;
    margin-bottom: 25px;
}

.main-header h1 {
    color: white;
    margin-bottom: 5px;
}

.main-header p {
    color: #D9E2EC;
    margin-bottom: 0px;
}

.section-header {
    color: #17324D;
    font-size: 22px;
    font-weight: 700;
    margin-top: 20px;
    margin-bottom: 10px;
}

.decision-card {
    background-color: white;
    padding: 30px;
    border-radius: 15px;
    text-align: center;
    box-shadow: 0px 3px 10px rgba(0,0,0,0.08);
    margin-top: 25px;
}

.approved {
    color: #16803C;
    font-size: 36px;
    font-weight: 800;
}

.denied {
    color: #C0392B;
    font-size: 36px;
    font-weight: 800;
}

.info-card {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0px 2px 8px rgba(0,0,0,0.06);
    margin-top: 20px;
}

div.stButton > button {
    width: 100%;
    background-color: #17324D;
    color: white;
    font-size: 18px;
    font-weight: 600;
    border-radius: 8px;
    padding: 12px;
}

</style>
""", unsafe_allow_html=True)


# ---------------------------------------------------------
# 5. Sidebar
# ---------------------------------------------------------

with st.sidebar:

    st.markdown(
        """
        <h2 style="color:white;">🏦 LoanLens</h2>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.markdown(
        """
        <p style="color:#D9E2EC;">
        <b>Model</b><br>
        Logistic Regression
        </p>

        <p style="color:#D9E2EC;">
        <b>Target</b><br>
        Loan Approval
        </p>

        <p style="color:#D9E2EC;">
        <b>Classification Threshold</b><br>
        50%
        </p>

        <p style="color:#D9E2EC;">
        <b>Class Weight</b><br>
        1 : 5
        </p>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.markdown(
        """
        <p style="color:#D9E2EC;">
        <b>Decision Guide</b><br><br>
        Enter the applicant's information and select
        <b>Predict Loan Approval</b> to receive the model's
        predicted decision.
        </p>
        """,
        unsafe_allow_html=True
    )


# ---------------------------------------------------------
# 6. Main Header
# ---------------------------------------------------------

st.markdown(
    """
    <div class="main-header">
        <h1>Loan Approval Decision</h1>
        <p>BUS 458 Interactive Decision Tool</p>
    </div>
    """,
    unsafe_allow_html=True
)


# ---------------------------------------------------------
# 7. Applicant Profile
# ---------------------------------------------------------

st.markdown(
    '<div class="section-header">Applicant Profile</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    employment_status = st.selectbox(
        "Employment Status",
        [
            "full_time",
            "part_time",
            "unemployed"
        ],
        format_func=lambda x: x.replace("_", " ").title()
    )

with col2:
    employment_sector = st.selectbox(
        "Employment Sector",
        [
            "communication_services",
            "consumer_discretionary",
            "consumer_staples",
            "energy",
            "financials",
            "health_care",
            "industrials",
            "information_technology",
            "materials",
            "real_estate",
            "utilities"
        ],
        format_func=lambda x: x.replace("_", " ").title()
    )


# ---------------------------------------------------------
# 8. Financial Profile
# ---------------------------------------------------------

st.markdown(
    '<div class="section-header">Financial Profile</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    granted_loan = st.number_input(
        "Granted Loan Amount",
        min_value=0.0,
        value=10000.0,
        step=500.0
    )

with col2:
    monthly_income = st.number_input(
        "Monthly Gross Income",
        min_value=0.0,
        value=5000.0,
        step=250.0
    )

with col3:
    monthly_housing = st.number_input(
        "Monthly Housing Payment",
        min_value=0.0,
        value=1500.0,
        step=100.0
    )


# ---------------------------------------------------------
# 9. Credit Profile
# ---------------------------------------------------------

st.markdown(
    '<div class="section-header">Credit Profile</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    fico_score = st.number_input(
        "FICO Score",
        min_value=300,
        max_value=850,
        value=700,
        step=1
    )

with col2:
    bankrupt_foreclose = st.selectbox(
        "Ever Bankrupt or Foreclose?",
        [0, 1],
        format_func=lambda x: "Yes" if x == 1 else "No"
    )


# ---------------------------------------------------------
# 10. Loan Details
# ---------------------------------------------------------

st.markdown(
    '<div class="section-header">Loan Details</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    reason = st.selectbox(
        "Reason for Loan",
        [
            "credit_card_refinancing",
            "debt_conslidation",
            "home_improvement",
            "major_purchase",
            "other"
        ],
        format_func=lambda x: x.replace("_", " ").title()
    )

with col2:
    lender = st.selectbox(
        "Lender",
        ["A", "B", "C"]
    )


# ---------------------------------------------------------
# 11. Prediction Button
# ---------------------------------------------------------

st.markdown("---")

predict_button = st.button(
    "Predict Loan Approval"
)


if predict_button:

    # -----------------------------------------------------
    # Create applicant DataFrame
    # -----------------------------------------------------

    input_data = pd.DataFrame({
        "Reason": [reason],
        "Granted_Loan_Amount": [granted_loan],
        "FICO_score": [fico_score],
        "Employment_Status": [employment_status],
        "Employment_Sector": [employment_sector],
        "Monthly_Gross_Income": [monthly_income],
        "Monthly_Housing_Payment": [monthly_housing],
        "Ever_Bankrupt_or_Foreclose": [bankrupt_foreclose],
        "Lender": [lender]
    })


    # -----------------------------------------------------
    # One-hot encode categorical variables
    # -----------------------------------------------------

    input_data_encoded = pd.get_dummies(
        input_data,
        columns=[
            "Reason",
            "Employment_Status",
            "Employment_Sector",
            "Lender"
        ],
        drop_first=True
    )


    # -----------------------------------------------------
    # Add any model columns missing from the applicant
    # -----------------------------------------------------

    for column in model_columns:

        if column not in input_data_encoded.columns:
            input_data_encoded[column] = 0


    # -----------------------------------------------------
    # Keep only model columns in exact training order
    # -----------------------------------------------------

    input_data_encoded = input_data_encoded[
        model_columns
    ]


    # -----------------------------------------------------
    # Make Prediction
    # -----------------------------------------------------

    prediction = model.predict(
        input_data_encoded
    )[0]

    probabilities = model.predict_proba(
        input_data_encoded
    )[0]

    approval_probability = probabilities[1]


    # -----------------------------------------------------
    # Display Prediction
    # -----------------------------------------------------

    if prediction == 1:

        st.markdown(
            f"""
            <div class="decision-card">
                <div class="approved">✓ LOAN APPROVED</div>

                <p style="font-size:20px;">
                    Predicted approval probability:
                    <b>{approval_probability:.1%}</b>
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    else:

        st.markdown(
            f"""
            <div class="decision-card">
                <div class="denied">✕ LOAN NOT APPROVED</div>

                <p style="font-size:20px;">
                    Predicted approval probability:
                    <b>{approval_probability:.1%}</b>
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )


# ---------------------------------------------------------
# 12. Model Information
# ---------------------------------------------------------

st.markdown(
    """
    <div class="info-card">

        <h3 style="color:#17324D;">
            Model Information
        </h3>

        <p>
            <b>Algorithm:</b> Logistic Regression
        </p>

        <p>
            <b>C:</b> 0.5
        </p>

        <p>
            <b>Class Weight:</b> 1:5
        </p>

        <p>
            <b>Accuracy:</b> 79.59%
        </p>

        <p>
            <b>Precision:</b> 26.83%
        </p>

        <p>
            <b>Recall:</b> 51.06%
        </p>

        <p>
            <b>F1 Score:</b> 35.18%
        </p>

        <p>
            <b>ROC-AUC:</b> 76.64%
        </p>

    </div>
    """,
    unsafe_allow_html=True
)
