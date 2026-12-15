
import streamlit as st
import math
from prediction_helper import predict

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------
st.set_page_config(
    page_title="Health Insurance Cost Predictor",
    page_icon="💚",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------
st.markdown("""
<style>

/* MAIN BACKGROUND */
.stApp {
    background: linear-gradient(
        180deg, #e7f6f3 0%, #f4fbf9 45%, #e6f4f1 100%
    );
    color: #0f2942;
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 3rem;
    max-width: 1240px;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg, #dcf3ee 0%, #eaf8f5 55%, #d5efe9 100%
    );
    border-right: 1px solid #c5e6df;
}

.brand-title {
    font-size: 24px;
    font-weight: 800;
    color: #0f2942;
}

.brand-sub {
    font-size: 23px;
    font-weight: 800;
    color: #087c6c;
    margin-bottom: 12px;
}

.brand-tagline {
    font-size: 15px;
    font-weight: 600;
    color: #263f55;
    border-bottom: 2px solid #9ad6ca;
    padding-bottom: 14px;
}

.sidebar-card {
    background: rgba(255,255,255,0.9);
    border: 1px solid #cde9e2;
    border-radius: 16px;
    padding: 16px;
    margin-bottom: 16px;
}

.sidebar-card-title {
    font-size: 16px;
    font-weight: 800;
    color: #0b2942;
    margin-bottom: 10px;
}

.feature-item {
    font-size: 14px;
    font-weight: 700;
    color: #18364f;
    margin-bottom: 10px;
}

.note-heading {
    color: #087c6c;
    font-weight: 800;
    margin-bottom: 6px;
}

.note-text {
    font-size: 13px;
    color: #263f55;
    line-height: 1.5;
}

/* MAIN HEADING */
.main-headline {
    font-size: 36px;
    font-weight: 900;
    color: #0b2942;
    margin-bottom: 5px;
}

.main-subheadline {
    color: #304c64;
    font-size: 15px;
    font-weight: 500;
}

.status-pill {
    background: #e6f6f2;
    border: 1px solid #b5e3d8;
    color: #086b5e;
    padding: 9px 14px;
    border-radius: 999px;
    font-size: 13px;
    font-weight: 800;
}

/* SECTION HEADINGS */
.stMarkdown h3 {
    color: #0b2942 !important;
    font-weight: 800 !important;
}

/* ALL INPUT LABELS */
div[data-testid="stWidgetLabel"] label,
div[data-testid="stWidgetLabel"] p {
    color: #102d46 !important;
    font-size: 15px !important;
    font-weight: 800 !important;
}

/* INPUT VALUES */
.stNumberInput input,
div[data-baseweb="select"] > div {
    background-color: #ffffff !important;
    color: #102d46 !important;
    border: 1px solid #a9c7c0 !important;
    border-radius: 10px !important;
    font-size: 15px !important;
    font-weight: 600 !important;
}

/* DROPDOWN TEXT */
div[data-baseweb="select"] span {
    color: #102d46 !important;
    font-weight: 600 !important;
}

/* INPUT FOCUS */
.stNumberInput input:focus,
div[data-baseweb="select"] > div:focus-within {
    border-color: #087c6c !important;
    box-shadow: 0 0 0 2px rgba(8,124,108,0.15) !important;
}

/* HELPER TEXT */
.stCaption {
    color: #40596e !important;
    font-weight: 500 !important;
}

/* SUBMIT BUTTON */
div[data-testid="stFormSubmitButton"] button {
    background: linear-gradient(90deg, #109982, #158b79);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 13px 24px;
    font-size: 16px;
    font-weight: 800;
    width: 100%;
}

div[data-testid="stFormSubmitButton"] button:hover {
    background: #0d826e;
    color: white;
}

/* PREMIUM RESULT */
[data-testid="stMetric"] {
    background: linear-gradient(90deg, #dcf3ee, #e7f7f4);
    border: 1px solid #9fd8ca;
    border-radius: 16px;
    padding: 22px;
}

[data-testid="stMetricLabel"] {
    color: #173d43 !important;
    font-size: 16px !important;
    font-weight: 800 !important;
}

[data-testid="stMetricValue"] {
    color: #062b27 !important;
    font-size: 42px !important;
    font-weight: 900 !important;
}

/* SUMMARY */
[data-testid="stMetricLabel"] {
    color: #18364f !important;
    font-weight: 800 !important;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------
with st.sidebar:

    st.markdown("""
    <div class="brand-title">💚 Health Insurance</div>
    <div class="brand-sub">Cost Predictor</div>

    <div class="brand-tagline">
        Know your estimated premium in seconds!
    </div>

    <div style="text-align:center;padding:25px 0;">
        <div style="font-size:64px;">🛡️🩺</div>
        <div style="font-size:12px;color:#264f48;font-weight:700;">
            Personal Cover & Risk Overview
        </div>
    </div>

    <div class="sidebar-card">
        <div class="sidebar-card-title">Key Features</div>
        <div class="feature-item">⚡ Quick & Easy Prediction</div>
        <div class="feature-item">📊 Based on Your Health Profile</div>
        <div class="feature-item">🛡️ Multiple Insurance Plans</div>
    </div>

    <div class="sidebar-card">
        <div class="note-heading">💡 Note</div>
        <p class="note-text">
            For educational and exploration purposes only.
            This estimate is not an insurance quote.
        </p>
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# DROPDOWN OPTIONS
# --------------------------------------------------
gender_options = ["Male", "Female"]

marital_options = ["Unmarried", "Married"]

bmi_options = [
    "Normal",
    "Obesity",
    "Overweight",
    "Underweight"
]

smoking_options = [
    "No Smoking",
    "Regular",
    "Occasional"
]

employment_options = [
    "Salaried",
    "Self-Employed",
    "Freelancer"
]

region_options = [
    "Northwest",
    "Southeast",
    "Northeast",
    "Southwest"
]

medical_history_options = [
    "No Disease",
    "Diabetes",
    "Heart Disease",
    "High Blood Pressure",
    "Thyroid",
    "Diabetes & High Blood Pressure",
    "Diabetes & Thyroid",
    "Heart Disease & High Blood Pressure",
    "Diabetes & Heart Disease"
]

insurance_options = ["Bronze", "Silver", "Gold"]


# --------------------------------------------------
# MAIN DASHBOARD
# --------------------------------------------------
st.markdown("""
<div class="main-headline">
    A Clearer View of Your Cover.
</div>

<div class="main-subheadline">
    Share a few details to see an estimated annual premium.
    It takes less than a minute.
</div>
<br>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="status-pill">💚 Health • Care • Secure Future</div>',
    unsafe_allow_html=True
)

st.write("")


# --------------------------------------------------
# INPUT FORM
# --------------------------------------------------
with st.form("premium_estimator", clear_on_submit=False):

    # APPLICANT DETAILS
    with st.container(border=True):

        st.markdown("### 👤 Applicant Details")

        st.caption(
            "Start with a few basics about the person seeking cover."
        )

        left_app, right_app = st.columns(2, gap="large")

        with left_app:

            age = st.number_input(
                "Age",
                min_value=18,
                max_value=100,
                value=30,
                step=1,
                key="applicant_age"
            )

            income_lakhs = st.number_input(
                "Annual Income (Lakhs)",
                min_value=0.0,
                max_value=200.0,
                value=10.0,
                step=0.5,
                key="annual_income"
            )

            gender = st.selectbox(
                "Gender",
                gender_options,
                key="applicant_gender"
            )

            region = st.selectbox(
                "Region",
                region_options,
                key="applicant_region"
            )

        with right_app:

            dependants = st.number_input(
                "Number of Dependants",
                min_value=0,
                max_value=20,
                value=0,
                step=1,
                key="applicant_dependants"
            )

            employment_status = st.selectbox(
                "Employment Status",
                employment_options,
                key="applicant_employment"
            )

            marital_status = st.selectbox(
                "Marital Status",
                marital_options,
                key="applicant_marital"
            )

            insurance_plan = st.selectbox(
                "Insurance Plan",
                insurance_options,
                key="applicant_insurance"
            )


    # HEALTH PROFILE
    with st.container(border=True):

        st.markdown("### 💚 Health Profile")

        st.caption(
            "These details help tailor the estimate to your health profile."
        )

        left_health, right_health = st.columns(2, gap="large")

        with left_health:

            bmi_category = st.selectbox(
                "BMI Category",
                bmi_options,
                key="health_bmi"
            )

            smoking_status = st.selectbox(
                "Smoking Status",
                smoking_options,
                key="health_smoking"
            )

        with right_health:

            medical_history = st.selectbox(
                "Medical History",
                medical_history_options,
                key="health_medical_history"
            )

            genetical_risk = st.number_input(
                "Genetic Risk Score",
                min_value=0,
                max_value=5,
                value=0,
                step=1,
                key="health_genetic_risk"
            )

            st.caption("Enter a score from 0 to 5.")

    submitted = st.form_submit_button(
        "🧮 Estimate Annual Premium →",
        use_container_width=True
    )


# --------------------------------------------------
# PREDICTION & RESULT
# --------------------------------------------------
if submitted:

    input_dict = {
        "Age": age,
        "Number of Dependants": dependants,
        "Income in Lakhs": income_lakhs,
        "Insurance Plan": insurance_plan,
        "Genetical Risk": genetical_risk,
        "Medical History": medical_history,
        "Gender": gender,
        "Region": region,
        "Marital Status": marital_status,
        "BMI Category": bmi_category,
        "Smoking Status": smoking_status,
        "Employment Status": employment_status,
    }

    try:

        prediction = float(predict(input_dict))

        if not math.isfinite(prediction):

            st.error("The model returned an invalid prediction.")

        elif prediction <= 0:

            st.error(
                "The model returned a non-positive premium. "
                "Please check your prediction model and training data."
            )

        else:

            # ======================================
            # PREMIUM RESULT
            # ======================================

            st.markdown("### 🛡️ Your Estimated Annual Premium")

            st.metric(
                label="Annual Premium",
                value=f"₹{prediction:,.0f}"
            )

            st.caption("Estimated amount per year.")

            # ======================================
            # APPLICANT SUMMARY
            # ======================================

            with st.expander(
                "📋 View Applicant & Health Summary",
                expanded=True
            ):

                c1, c2, c3, c4 = st.columns(4)

                c1.metric("Age", f"{age} years")

                c2.metric(
                    "Annual Income",
                    f"₹{income_lakhs:.1f} Lakhs"
                )

                c3.metric("Insurance Plan", insurance_plan)

                c4.metric("Dependants", dependants)

                st.divider()

                col1, col2 = st.columns(2)

                with col1:

                    st.write(f"**Gender:** {gender}")
                    st.write(f"**Marital Status:** {marital_status}")
                    st.write(f"**Employment:** {employment_status}")
                    st.write(f"**Region:** {region}")

                with col2:

                    st.write(f"**BMI Category:** {bmi_category}")
                    st.write(f"**Smoking Status:** {smoking_status}")
                    st.write(f"**Medical History:** {medical_history}")
                    st.write(
                        f"**Genetic Risk:** {genetical_risk}/5"
                    )

    except Exception as e:

        st.error(
            "Unable to calculate the premium. "
            "Please check prediction_helper.py and your model files."
        )

        st.exception(e)



