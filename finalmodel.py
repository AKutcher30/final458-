# -*- coding: utf-8 -*-
"""
Final Project Loan Approval Model
"""

import streamlit as st
import pickle
import pandas as pd

# ---------------------------------------------------------
# 1. PAGE SETUP
# ---------------------------------------------------------

st.set_page_config(
    page_title="Loan Approval Prediction",
    page_icon="📋",
    layout="centered"
)

# ---------------------------------------------------------
# 2. 
# ---------------------------------------------------------

st.markdown(
    """
    <style>

    /* White background and black text */
    .stApp {
        background-color: white;
        color: black;
    }

    /* Main banner */
    .main-banner {
        background-color: #CC0000;
        color: white;
        padding: 22px;
        text-align: center;
        border-radius: 8px;
        margin-bottom: 25px;
    }

    .main-banner h1 {
        color: white;
        margin: 0;
        font-size: 32px;
    }

    /* Section headers */
    .section-header {
        color: #CC0000;
        font-size: 21px;
        font-weight: bold;
        border-bottom: 2px solid #CC0000;
        padding-bottom: 6px;
        margin-top: 20px;
        margin-bottom: 15px;
    }

    /* Labels */
    label {
        color: black !important;
    }

    /* Input text */
    input, textarea {
        color: black !important;
    }

    /* -----------------------------------------------------
       WHITE INPUT BOXES - NO BORDERS
       ----------------------------------------------------- */

    /* ALL NUMBER INPUT ELEMENTS */
    [data-testid="stNumberInput"] * {
        background: white !important;
        background-color: white !important;
        color: black !important;
        border: none !important;
        box-shadow: none !important;
    }

    /* Number input text */
    [data-testid="stNumberInput"] input {
        background: white !important;
        background-color: white !important;
        color: black !important;
        border: none !important;
        box-shadow: none !important;
        -webkit-text-fill-color: black !important;
    }

    /* Number input +/- buttons */
    [data-testid="stNumberInput"] button {
        background: white !important;
        background-color: white !important;
        color: black !important;
        border: none !important;
    }

    /* Number input icons */
    [data-testid="stNumberInput"] svg {
        fill: black !important;
        color: black !important;
    }

    /* ALL SELECT BOX ELEMENTS */
    [data-testid="stSelectbox"] * {
        background: white !important;
        background-color: white !important;
        color: black !important;
        border: none !important;
        box-shadow: none !important;
    }

    /* Select box text */
    [data-testid="stSelectbox"] span {
        color: black !important;
        -webkit-text-fill-color: black !important;
    }

    /* Select box arrow */
    [data-testid="stSelectbox"] svg {
        fill: black !important;
        color: black !important;
    }

    /* Remove focus effects */
    [data-testid="stNumberInput"] *,
    [data-testid="stSelectbox"] * {
        outline: none !important;
    }

    /* Predict button */
    .stButton > button {
        background-color: #CC0000;
        color: white;
        border: none;
        border-radius: 6px;
        padding: 10px 25px;
        font-size: 16px;
        font-weight: bold;
        width: 100%;
    }

    .stButton > button:hover {
        background-color: #990000;
        color: white;
    }

    /* Result boxes */
    .approval-box {
        background-color: #e8f5e9;
        border-left: 6px solid #2e7d32;
        padding: 18px;
        border-radius: 6px;
        margin-top: 20px;
    }

    .denial-box {
        background-color: #ffebee;
        border-left: 6px solid #c62828;
        padding: 18px;
        border-radius: 6px;
        margin-top: 20px;
    }

    .result-title {
        font-size: 22px;
        font-weight: bold;
        margin-bottom: 8px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ---------------------------------------------------------
# 3. PAGE TITLE
# ---------------------------------------------------------

st.markdown(
    """
    <div class="main-banner">
        <h1>Loan Approval Decision</h1>
    </div>
    """,
    unsafe_allow_html=True
)

# ---------------------------------------------------------
# 4. LOAD MODEL
# ---------------------------------------------------------

@st.cache_resource
def load_model():
    with open("my_model.pkl", "rb") as file:
        return pickle.load(file)

model = load_model()

# ---------------------------------------------------------
# 5. MODEL COLUMNS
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
# 6. APPLICANT PROFILE
# ---------------------------------------------------------

st.markdown(
    '<div class="section-header">Applicant Profile</div>',
    unsafe_allow_html=True
)

employment_status = st.selectbox(
    "Employment Status",
    ["Full-time", "Part-time", "Unemployed"]
)

employment_sector = st.selectbox(
    "Employment Sector",
    [
        "Communication Services",
        "Consumer Discretionary",
        "Consumer Staples",
        "Energy",
        "Financials",
        "Health Care",
        "Industrials",
        "Information Technology",
        "Materials",
        "Real Estate",
        "Utilities"
    ]
)

# ---------------------------------------------------------
# 7. FINANCIAL PROFILE
# ---------------------------------------------------------

st.markdown(
    '<div class="section-header">Financial Profile</div>',
    unsafe_allow_html=True
)

monthly_income = st.number_input(
    "Monthly Gross Income",
    min_value=0.0,
    value=5000.0,
    step=100.0
)

monthly_housing = st.number_input(
    "Monthly Housing Payment",
    min_value=0.0,
    value=1500.0,
    step=50.0
)

# ---------------------------------------------------------
# 8. CREDIT PROFILE
# ---------------------------------------------------------

st.markdown(
    '<div class="section-header">Credit Profile</div>',
    unsafe_allow_html=True
)

fico_score = st.number_input(
    "FICO Score",
    min_value=300,
    max_value=850,
    value=700,
    step=1
)

bankrupt_foreclose = st.selectbox(
    "Ever Bankrupt or Foreclose",
    ["No", "Yes"]
)

# ---------------------------------------------------------
# 9. LOAN DETAILS
# ---------------------------------------------------------

st.markdown(
    '<div class="section-header">Loan Details</div>',
    unsafe_allow_html=True
)

loan_amount = st.number_input(
    "Granted Loan Amount",
    min_value=0.0,
    value=10000.0,
    step=500.0
)

reason = st.selectbox(
    "Loan Reason",
    [
        "Credit Card Refinancing",
        "Debt Consolidation",
        "Home Improvement",
        "Major Purchase",
        "Other"
    ]
)

lender = st.selectbox(
    "Lender",
    ["A", "B", "C"]
)

# ---------------------------------------------------------
# 10. PREDICTION
# ---------------------------------------------------------

st.write("")

if st.button("Predict Loan Approval"):

    # Create empty input row using the exact model columns
    input_data = pd.DataFrame(
        0,
        index=[0],
        columns=model_columns
    )

    # Numeric variables
    input_data["Granted_Loan_Amount"] = loan_amount
    input_data["FICO_score"] = fico_score
    input_data["Monthly_Gross_Income"] = monthly_income
    input_data["Monthly_Housing_Payment"] = monthly_housing

    # Binary variable
    input_data["Ever_Bankrupt_or_Foreclose"] = (
        1 if bankrupt_foreclose == "Yes" else 0
    )

    # Reason
    reason_column_map = {
        "Credit Card Refinancing": "Reason_credit_card_refinancing",
        "Debt Consolidation": "Reason_debt_conslidation",
        "Home Improvement": "Reason_home_improvement",
        "Major Purchase": "Reason_major_purchase",
        "Other": "Reason_other"
    }

    input_data[reason_column_map[reason]] = 1

    # Employment status
    if employment_status == "Part-time":
        input_data["Employment_Status_part_time"] = 1
    elif employment_status == "Unemployed":
        input_data["Employment_Status_unemployed"] = 1

    # Employment sector
    sector_column_map = {
        "Communication Services":
            "Employment_Sector_communication_services",
        "Consumer Discretionary":
            "Employment_Sector_consumer_discretionary",
        "Consumer Staples":
            "Employment_Sector_consumer_staples",
        "Energy":
            "Employment_Sector_energy",
        "Financials":
            "Employment_Sector_financials",
        "Health Care":
            "Employment_Sector_health_care",
        "Industrials":
            "Employment_Sector_industrials",
        "Information Technology":
            "Employment_Sector_information_technology",
        "Materials":
            "Employment_Sector_materials",
        "Real Estate":
            "Employment_Sector_real_estate",
        "Utilities":
            "Employment_Sector_utilities"
    }

    input_data[sector_column_map[employment_sector]] = 1

    # Lender
    if lender == "B":
        input_data["Lender_B"] = 1
    elif lender == "C":
        input_data["Lender_C"] = 1

    # Make sure columns are in exact model order
    input_data = input_data[model_columns]

    # -----------------------------------------------------
    # 11. PREDICTION
    # -----------------------------------------------------

    prediction = model.predict(input_data)[0]
    approval_probability = model.predict_proba(input_data)[0][1]

    # -----------------------------------------------------
    # 12. DISPLAY RESULT
    # -----------------------------------------------------

    if prediction == 1:

        st.markdown(
            f"""
            <div class="approval-box">
                <div class="result-title">✓ LOAN APPROVED</div>
                <p>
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
            <div class="denial-box">
                <div class="result-title">✕ LOAN NOT APPROVED</div>
                <p>
                    Predicted approval probability:
                    <b>{approval_probability:.1%}</b>
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )
