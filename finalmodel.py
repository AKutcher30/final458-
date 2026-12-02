# -*- coding: utf-8 -*-
"""
Final Project Loan Approval Model
"""

import streamlit as st
import pickle
import pandas as pd
import sklearn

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

    /* Main background */
    .stApp {
        background-color: #F4F6F8;
    }

    /* Header */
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

    /* Section headers */
    .section-header {
        color: #17324D;
        font-size: 21px;
        font-weight: 700;
        margin-top: 10px;
        margin-bottom: 12px;
    }

    /* Decision card */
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

    /* Information card */
    .info-card {
        background-color: white;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #D9DEE3;
        margin-top: 20px;
    }

    /* Sidebar */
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