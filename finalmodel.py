# -*- coding: utf-8 -*-
"""
Final Project Loan Approval Model
"""

import streamlit as st
import pickle
import pandas as pd

st.write("Python environment test")

try:
    import sklearn
    st.write("scikit-learn version:", sklearn.__version__)
except Exception as e:
    st.error(f"scikit-learn import failed: {e}")
    st.stop()
    
# ---------------------------------------------------------
# 1. PAGE CONFIGURATION & MODEL LOADING
# ---------------------------------------------------------

st.set_page_config(
    page_title="Loan Approval Model",
    page_icon="🏦",
    layout="wide"
)


# Updated way to load for performance
# (Essential for GitHub/Streamlit Cloud deployment)
@st.cache_resource
def load_model():
    with open("my_model.pkl", "rb") as file:
        return pickle.load(file)


@st.cache_resource
def load_scaler():
    with open("scaler.pkl", "rb") as file:
        return pickle.load(file)


@st.cache_resource
def load_feature_columns():
    with open("feature_columns.pkl", "rb") as file:
        return pickle.load(file)


model = load_model()
scaler = load_scaler()
model_columns = load_feature_columns()


# ---------------------------------------------------------
# 2. CUSTOM PAGE STYLING
# ---------------------------------------------------------

st.markdown(
    """
    <style>

    .stApp {
        background-color: #F4F6F8;
    }

    .main-header {
        background-color: #17324D;
        padding: 25px 30px;
        border-radius: 12px;
        margin-bottom: 25px;
    }

    .main-header h1 {
        color: white;
        margin: 0;
        font-size: 34px;
    }

    .main-header p {
        color: #D9E4ED;
        margin-top: 8px;
        font-size: 16px;
    }

    .section-header {
        color: #17324D;
        font-size: 21px;
        font-weight: 700;
        margin-top: 10px;
        margin-bottom: 12px;
    }

    .decision-card {
        background-color: white;
        padding: 30px;
        border-radius: 14px;
        text-align: center;
        border: 1px solid #D9DEE3;
        box-shadow: 0 3px 10px rgba(0, 0, 0, 0.06);
        margin-top: 15px;
    }

    .decision-title {
        color: #5B6670;
        font-size: 16px;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 1px;
    }

    .decision-approved {
        color: #16803C;
        font-size: 34px;
        font-weight: 800;
        margin: 10px 0;
    }

    .decision-denied {
        color: #C0392B;
        font-size: 34px;
        font-weight: 800;
        margin: 10px 0;
    }

    .probability {
        color: #17324D;
        font-size: 30px;
        font-weight: 700;
    }

    .decision-text {
        color: #5B6670;
        font-size: 15px;
        margin-top: 8px;
    }

    .info-card {
        background-color: white;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #D9DEE3;
        margin-top: 20px;
    }

    section[data-testid="stSidebar"] {
        background-color: #17324D;
    }

    section[data-testid="stSidebar"] * {
        color: white;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ---------------------------------------------------------
# 3. SIDEBAR
# ---------------------------------------------------------

with st.sidebar:

    st.markdown("## 🏦 LoanLens")

    st.write(
        "Interactive loan approval analysis "
        "for the BUS 458 final project."
    )

    st.divider()

    st.markdown("### Model Information")

    st.write("**Model:** Logistic Regression")
    st.write("**Target:** Loan Approval")
    st.write("**Classification Threshold:** 50%")
    st.write("**Class Weight:** 1:5")

    st.divider()

    st.markdown("### Decision Guide")

    st.write(
        "The model estimates the probability that an "
        "applicant will be approved based on the "
        "information entered."
    )

    st.caption(
        "This application is intended for academic "
        "demonstration purposes."
    )


# ---------------------------------------------------------
# 4. PAGE HEADER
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
# 5. INPUT FORM
# ---------------------------------------------------------

st.markdown(
    '<div class="section-header">Applicant Financial Profile</div>',
    unsafe_allow_html=True
)


# ---------------------------------------------------------
# APPLICANT PROFILE
# ---------------------------------------------------------

st.markdown("### 👤 Applicant Profile")

col1, col2 = st.columns(2)

with col1:

    employment_status = st.selectbox(
        "Employment Status",
        [
            "full_time",
            "part_time",
            "unemployed"
        ]
    )


with col2:

    employment_sector = st.selectbox(
        "Employment Sector",
        [
            "financials",
            "information_technology",
            "health_care",
            "real_estate",
            "utilities",
            "industrials",
            "energy",
            "consumer_staples",
            "materials",
            "consumer_discretionary",
            "communication_services",
            "Unknown"
        ]
    )


st.divider()


# ---------------------------------------------------------
# FINANCIAL PROFILE
# ---------------------------------------------------------

st.markdown("### 💰 Financial Profile")

col1, col2, col3 = st.columns(3)

with col1:

    granted_loan = st.number_input(
        "Granted Loan Amount ($)",
        min_value=0.0,
        max_value=1000000.0,
        value=20000.0,
        step=1000.0
    )


with col2:

    monthly_income = st.number_input(
        "Monthly Gross Income ($)",
        min_value=0.0,
        max_value=1000000.0,
        value=5000.0,
        step=500.0
    )


with col3:

    monthly_housing = st.number_input(
        "Monthly Housing Payment ($)",
        min_value=0.0,
        max_value=100000.0,
        value=1500.0,
        step=100.0
    )


st.divider()


# ---------------------------------------------------------
# CREDIT PROFILE
# ---------------------------------------------------------

st.markdown("### 📊 Credit Profile")

col1, col2 = st.columns(2)

with col1:

    fico_score = st.number_input(
        "FICO Score",
        min_value=300.0,
        max_value=850.0,
        value=700.0,
        step=1.0
    )


with col2:

    bankruptcy = st.selectbox(
        "Ever Bankrupt or Foreclose?",
        [0, 1],
        format_func=lambda x: "No" if x == 0 else "Yes"
    )


st.divider()


# ---------------------------------------------------------
# LOAN DETAILS
# ---------------------------------------------------------

st.markdown("### 📄 Loan Details")

col1, col2 = st.columns(2)

with col1:

    reason = st.selectbox(
        "Reason for Loan",
        [
            "credit_card_refinancing",
            "home_improvement",
            "other",
            "cover_an_unexpected_cost",
            "major_purchase",
            "debt_conslidation"
        ]
    )


with col2:

    lender = st.selectbox(
        "Lender",
        ["A", "B", "C"]
    )


# ---------------------------------------------------------
# 6. DATA PREPROCESSING
# ---------------------------------------------------------

# Assemble the live user inputs into a 1-row DataFrame

input_data = pd.DataFrame({
    "Reason": [reason],
    "Granted_Loan_Amount": [granted_loan],
    "FICO_score": [fico_score],
    "Employment_Status": [employment_status],
    "Employment_Sector": [employment_sector],
    "Monthly_Gross_Income": [monthly_income],
    "Monthly_Housing_Payment": [monthly_housing],
    "Ever_Bankrupt_or_Foreclose": [bankruptcy],
    "Lender": [lender]
})


# ---------------------------------------------------------
# 7. ONE-HOT ENCODE CATEGORICAL VARIABLES
# ---------------------------------------------------------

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


# ---------------------------------------------------------
# 8. ALIGN COLUMNS TO TRAINING DATA
# ---------------------------------------------------------

for col in model_columns:

    if col not in input_data_encoded.columns:
        input_data_encoded[col] = 0


# Reorder columns to match training order exactly

input_data_encoded = input_data_encoded[model_columns]


# ---------------------------------------------------------
# 9. SCALE NUMERIC VARIABLES
# ---------------------------------------------------------

numeric_cols = [
    "Granted_Loan_Amount",
    "FICO_score",
    "Monthly_Gross_Income",
    "Monthly_Housing_Payment"
]


input_data_scaled = input_data_encoded.copy()


input_data_scaled[numeric_cols] = scaler.transform(
    input_data_encoded[numeric_cols]
)


# ---------------------------------------------------------
# 10. PREDICTION & BUSINESS LOGIC
# ---------------------------------------------------------

st.divider()

if st.button(
    "Evaluate Loan Application",
    type="primary",
    use_container_width=True
):

    # Get prediction

    prediction = model.predict(
        input_data_scaled
    )[0]

    # Get probabilities

    probabilities = model.predict_proba(
        input_data_scaled
    )[0]


    # Probability of Approval = Class 1

    approval_probability = probabilities[1]


    # -----------------------------------------------------
    # 11. DECISION RESULT
    # -----------------------------------------------------

    st.markdown(
        '<div class="section-header">Loan Decision</div>',
        unsafe_allow_html=True
    )


    if prediction == 1:

        st.markdown(
            f"""
            <div class="decision-card">
                <div class="decision-title">
                    Model Prediction
                </div>

                <div class="decision-approved">
                    ✓ APPROVED
                </div>

                <div class="probability">
                    {approval_probability * 100:.1f}%
                </div>

                <div class="decision-text">
                    Estimated probability of loan approval
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.success(
            f"The model predicts that this applicant is "
            f"likely to be approved, with an estimated "
            f"approval probability of "
            f"{approval_probability * 100:.1f}%."
        )


    else:

        st.markdown(
            f"""
            <div class="decision-card">
                <div class="decision-title">
                    Model Prediction
                </div>

                <div class="decision-denied">
                    ✕ NOT APPROVED
                </div>

                <div class="probability">
                    {approval_probability * 100:.1f}%
                </div>

                <div class="decision-text">
                    Estimated probability of loan approval
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.warning(
            f"The model predicts that this applicant is "
            f"unlikely to be approved, with an estimated "
            f"approval probability of "
            f"{approval_probability * 100:.1f}%."
        )


    # -----------------------------------------------------
    # 12. MODEL INFORMATION
    # -----------------------------------------------------

    st.markdown(
        """
        <div class="info-card">

        <h4>About this Model</h4>

        <p>
        This application uses the final Logistic Regression
        model developed for the BUS 458 final project.
        The model predicts the likelihood of loan approval
        using applicant financial, employment, credit,
        and lender information.
        </p>

        <p>
        A probability of at least 50% is classified as
        <strong>Approved</strong>, consistent with the
        classification threshold used in the project.
        </p>

        </div>
        """,
        unsafe_allow_html=True
    )
