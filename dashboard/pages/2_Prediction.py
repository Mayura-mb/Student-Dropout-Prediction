
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# -------------------------------------------------------
# PAGE CONFIGURATION
# -------------------------------------------------------
st.set_page_config(
    page_title="Student Dropout Prediction",
    page_icon="🎯",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent.parent

# -------------------------------------------------------
# THEME - SAGE GREEN, CREAM, WHITE AND MUSTARD
# -------------------------------------------------------
st.markdown("""

<style>
    /* --------------------------------
       MAIN BACKGROUND
    -------------------------------- */
    .stApp {
        background-color: #F8F7EF;
    }

    .main .block-container {
        padding-top: 1.5rem;
        max-width: 1450px;
    }

    /* --------------------------------
       SIDEBAR
    -------------------------------- */
    [data-testid="stSidebar"] {
        background-color: #E8EFE5;
        border-right: 1px solid #D8E3D5;
    }

    [data-testid="stSidebar"] * {
        color: #365C4C;
    }

    /* --------------------------------
       HEADINGS
    -------------------------------- */
    h1, h2, h3 {
        color: #365C4C !important;
    }

    .page-subtitle {
        color: #718276;
        font-size: 15px;
        margin-top: -8px;
        margin-bottom: 20px;
    }

    .section-note {
        color: #718276;
        font-size: 13px;
    }

    /* --------------------------------
       METRIC CARDS
    -------------------------------- */
    [data-testid="stMetric"] {
        background: #FFFFFF;
        border: 1px solid #E9E4D5;
        border-top: 4px solid #D9B653;
        padding: 18px;
        border-radius: 14px;
        box-shadow: 0 3px 12px rgba(60, 85, 65, 0.05);
    }

    [data-testid="stMetricLabel"] {
        color: #718276 !important;
    }

    [data-testid="stMetricValue"] {
        color: #47745B !important;
        font-weight: 700;
    }

    /* --------------------------------
       BUTTONS
    -------------------------------- */
    div.stButton > button,
    div[data-testid="stFormSubmitButton"] > button {
        background-color: #64866B;
        color: #FFFFFF;
        border: none;
        border-radius: 10px;
        padding: 12px;
        font-weight: 650;
        min-height: 48px;
    }

    div.stButton > button:hover,
    div[data-testid="stFormSubmitButton"] > button:hover {
        background-color: #496B53;
        color: #FFFFFF;
        border: none;
    }

    /* --------------------------------
       RESULT CARD
    -------------------------------- */
    .result-card {
        background: #FFFFFF;
        border: 1px solid #E9E4D5;
        border-radius: 14px;
        padding: 22px;
        margin: 10px 0;
    }

    /* --------------------------------
       FOOTER
    -------------------------------- */
    .footer {
        text-align: center;
        color: #849184;
        padding: 22px;
        font-size: 13px;
    }

    /* --------------------------------
       DIVIDERS
    -------------------------------- */
    hr {
        border-color: #E8E3D5 !important;
    }

    /* --------------------------------
       TABS
    -------------------------------- */
    .stTabs [data-baseweb="tab-highlight"] {
        background-color: #64866B !important;
    }

    .stTabs button[data-baseweb="tab"][aria-selected="true"] {
        color: #47745B !important;
    }

    .stTabs button[data-baseweb="tab"]:hover {
        color: #64866B !important;
    }

    /* --------------------------------
       INPUT FIELDS
    -------------------------------- */
    div[data-baseweb="select"] > div {
        border-color: #D8E3D5;
    }

    div[data-baseweb="select"] > div:focus-within {
        border-color: #64866B;
    }

    /* --------------------------------
       SLIDERS
    -------------------------------- */
    div[data-testid="stSlider"] [data-baseweb="slider"] div[role="slider"] {
        background-color: #64866B;
    }

    /* --------------------------------
       CUSTOM PROBABILITY BAR COLORS
       Used with custom HTML bars
    -------------------------------- */
    .graduate-bar {
        background-color: #64866B;
    }

    .dropout-bar {
        background-color: #D9B653;
    }

    .probability-track {
        width: 100%;
        height: 13px;
        background-color: #E8EFE5;
        border-radius: 10px;
        overflow: hidden;
    }
</style>

""", unsafe_allow_html=True)


# -------------------------------------------------------
# LOAD MODEL AND DATA
# -------------------------------------------------------
@st.cache_resource
def load_model():
    return joblib.load(BASE_DIR / "student_dropout_model.pkl")


@st.cache_data
def load_data():
    return pd.read_csv(
        BASE_DIR / "cleaned_student_data.csv",
        sep=";"
    )


try:
    model = load_model()
    df = load_data()

except FileNotFoundError as e:
    st.error(f"Required project file not found: {e}")
    st.stop()

except Exception as e:
    st.error(f"Unable to load the model or dataset: {e}")
    st.stop()


# -------------------------------------------------------
# HEADER
# -------------------------------------------------------
st.title("🎯 Student Dropout Prediction")

st.markdown("""
<div class="page-subtitle">
Enter student details to estimate the likelihood of graduation
or dropout using the trained Random Forest model.
</div>
""", unsafe_allow_html=True)

st.info(
    "Complete the student information below and select "
    "**Predict Student Status** to generate a prediction report."
)


# -------------------------------------------------------
# INPUT FORM
# -------------------------------------------------------
with st.form("student_prediction_form"):

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "👤 Personal",
        "🎓 Academic",
        "👨‍👩‍👧 Family & Finance",
        "📚 Semester",
        "🌍 Economy"
    ])

    # ---------------------------------------------------
    # PERSONAL INFORMATION
    # ---------------------------------------------------
    with tab1:
        st.subheader("Personal Information")
        st.caption("Enter the student's demographic details.")

        col1, col2 = st.columns(2)

        with col1:
            marital_status = st.selectbox(
                "Marital Status",
                sorted(df["marital_status"].dropna().unique())
            )

            gender = st.selectbox(
                "Gender",
                ["Female", "Male"]
            )

            nationality = st.selectbox(
                "Nationality",
                sorted(df["nationality"].dropna().unique())
            )

        with col2:
            age_at_enrollment = st.slider(
                "Age at Enrollment",
                int(df["age_at_enrollment"].min()),
                int(df["age_at_enrollment"].max()),
                min(20, int(df["age_at_enrollment"].max()))
            )

            displaced = st.selectbox(
                "Displaced",
                ["No", "Yes"]
            )

            international_student = st.selectbox(
                "International Student",
                ["No", "Yes"]
            )

    # ---------------------------------------------------
    # ACADEMIC INFORMATION
    # ---------------------------------------------------
    with tab2:
        st.subheader("Academic Information")
        st.caption("Enter admission and previous qualification details.")

        col1, col2 = st.columns(2)

        with col1:
            application_mode = st.selectbox(
                "Application Mode",
                sorted(df["application_mode"].dropna().unique())
            )

            application_order = st.slider(
                "Application Order",
                int(df["application_order"].min()),
                int(df["application_order"].max()),
                int(df["application_order"].min())
            )

            course = st.selectbox(
                "Course",
                sorted(df["course"].dropna().unique())
            )

            attendance = st.selectbox(
                "Attendance",
                ["Daytime", "Evening"]
            )

        with col2:
            previous_qualification = st.selectbox(
                "Previous Qualification",
                sorted(df["previous_qualification"].dropna().unique())
            )

            previous_qualification_grade = st.slider(
                "Previous Qualification Grade",
                0.0, 200.0, 140.0
            )

            admission_grade = st.slider(
                "Admission Grade",
                0.0, 200.0, 130.0
            )

    # ---------------------------------------------------
    # FAMILY AND FINANCIAL INFORMATION
    # ---------------------------------------------------
    with tab3:
        st.subheader("Family Information")

        col1, col2 = st.columns(2)

        with col1:
            mother_qualification = st.selectbox(
                "Mother Qualification",
                sorted(df["mother_qualification"].dropna().unique())
            )

            mother_occupation = st.selectbox(
                "Mother Occupation",
                sorted(df["mother_occupation"].dropna().unique())
            )

        with col2:
            father_qualification = st.selectbox(
                "Father Qualification",
                sorted(df["father_qualification"].dropna().unique())
            )

            father_occupation = st.selectbox(
                "Father Occupation",
                sorted(df["father_occupation"].dropna().unique())
            )

        st.divider()
        st.subheader("Financial Information")

        col1, col2 = st.columns(2)

        with col1:
            debtor = st.selectbox(
                "Debtor",
                ["No", "Yes"]
            )

            scholarship_holder = st.selectbox(
                "Scholarship Holder",
                ["No", "Yes"]
            )

        with col2:
            tuition_fees_up_to_date = st.selectbox(
                "Tuition Fees Up To Date",
                ["Yes", "No"]
            )

            educational_special_needs = st.selectbox(
                "Educational Special Needs",
                ["No", "Yes"]
            )

    # ---------------------------------------------------
    # SEMESTER PERFORMANCE
    # ---------------------------------------------------
    with tab4:
        st.subheader("First Semester Performance")

        col1, col2 = st.columns(2)

        with col1:
            curricular_units_1st_sem_credited = st.number_input(
                "First Semester Credited Units",
                min_value=0,
                value=0
            )

            curricular_units_1st_sem_enrolled = st.number_input(
                "First Semester Enrolled Units",
                min_value=0,
                value=6
            )

            curricular_units_1st_sem_evaluations = st.number_input(
                "First Semester Evaluations",
                min_value=0,
                value=6
            )

        with col2:
            curricular_units_1st_sem_approved = st.number_input(
                "First Semester Approved Units",
                min_value=0,
                value=5
            )

            curricular_units_1st_sem_grade = st.slider(
                "First Semester Average Grade",
                0.0, 20.0, 12.0
            )

            curricular_units_1st_sem_without_evaluations = st.number_input(
                "First Semester Without Evaluations",
                min_value=0,
                value=0
            )

        st.divider()
        st.subheader("Second Semester Performance")

        col1, col2 = st.columns(2)

        with col1:
            curricular_units_2nd_sem_credited = st.number_input(
                "Second Semester Credited Units",
                min_value=0,
                value=0
            )

            curricular_units_2nd_sem_enrolled = st.number_input(
                "Second Semester Enrolled Units",
                min_value=0,
                value=6
            )

            curricular_units_2nd_sem_evaluations = st.number_input(
                "Second Semester Evaluations",
                min_value=0,
                value=6
            )

        with col2:
            curricular_units_2nd_sem_approved = st.number_input(
                "Second Semester Approved Units",
                min_value=0,
                value=5
            )

            curricular_units_2nd_sem_grade = st.slider(
                "Second Semester Average Grade",
                0.0, 20.0, 12.0
            )

            curricular_units_2nd_sem_without_evaluations = st.number_input(
                "Second Semester Without Evaluations",
                min_value=0,
                value=0
            )

    # ---------------------------------------------------
    # ECONOMIC INDICATORS
    # ---------------------------------------------------
    with tab5:
        st.subheader("Economic Indicators")
        st.caption("Enter the economic indicators used by the model.")

        col1, col2, col3 = st.columns(3)

        with col1:
            unemployment_rate = st.slider(
                "Unemployment Rate",
                0.0, 25.0, 10.8
            )

        with col2:
            inflation_rate = st.slider(
                "Inflation Rate",
                -5.0, 15.0, 1.4
            )

        with col3:
            gdp = st.slider(
                "GDP Growth",
                -10.0, 10.0, 1.7
            )

    st.divider()

    predict = st.form_submit_button(
        "🎯 Predict Student Status",
        use_container_width=True
    )


# -------------------------------------------------------
# PREDICTION
# -------------------------------------------------------
if predict:

    # Encode dropdown values
    gender_value = 1 if gender == "Male" else 0
    displaced_value = 1 if displaced == "Yes" else 0
    international_value = 1 if international_student == "Yes" else 0
    attendance_value = 1 if attendance == "Evening" else 0
    debtor_value = 1 if debtor == "Yes" else 0
    scholarship_value = 1 if scholarship_holder == "Yes" else 0
    tuition_value = 1 if tuition_fees_up_to_date == "Yes" else 0
    special_needs_value = 1 if educational_special_needs == "Yes" else 0

    # Create input with the existing model features
    input_data = pd.DataFrame([{
        "marital_status": marital_status,
        "application_mode": application_mode,
        "application_order": application_order,
        "course": course,
        "daytime_evening_attendance": attendance_value,
        "previous_qualification": previous_qualification,
        "previous_qualification_grade": previous_qualification_grade,
        "nationality": nationality,
        "mother_qualification": mother_qualification,
        "father_qualification": father_qualification,
        "mother_occupation": mother_occupation,
        "father_occupation": father_occupation,
        "admission_grade": admission_grade,
        "displaced": displaced_value,
        "educational_special_needs": special_needs_value,
        "debtor": debtor_value,
        "tuition_fees_up_to_date": tuition_value,
        "gender": gender_value,
        "scholarship_holder": scholarship_value,
        "age_at_enrollment": age_at_enrollment,
        "international_student": international_value,
        "curricular_units_1st_sem_credited": curricular_units_1st_sem_credited,
        "curricular_units_1st_sem_enrolled": curricular_units_1st_sem_enrolled,
        "curricular_units_1st_sem_evaluations": curricular_units_1st_sem_evaluations,
        "curricular_units_1st_sem_approved": curricular_units_1st_sem_approved,
        "curricular_units_1st_sem_grade": curricular_units_1st_sem_grade,
        "curricular_units_1st_sem_without_evaluations": curricular_units_1st_sem_without_evaluations,
        "curricular_units_2nd_sem_credited": curricular_units_2nd_sem_credited,
        "curricular_units_2nd_sem_enrolled": curricular_units_2nd_sem_enrolled,
        "curricular_units_2nd_sem_evaluations": curricular_units_2nd_sem_evaluations,
        "curricular_units_2nd_sem_approved": curricular_units_2nd_sem_approved,
        "curricular_units_2nd_sem_grade": curricular_units_2nd_sem_grade,
        "curricular_units_2nd_sem_without_evaluations": curricular_units_2nd_sem_without_evaluations,
        "unemployment_rate": unemployment_rate,
        "inflation_rate": inflation_rate,
        "gdp": gdp
    }])

    try:
        # Match the exact feature order used during training
        expected_features = list(model.feature_names_in_)
        input_data = input_data[expected_features]

        # Generate prediction and probabilities
        prediction = model.predict(input_data)[0]
        probabilities = model.predict_proba(input_data)[0]

        classes = list(model.classes_)
        graduate_probability = probabilities[classes.index(0)] * 100
        dropout_probability = probabilities[classes.index(1)] * 100

    except Exception as e:
        st.error(f"Unable to generate prediction: {e}")
        st.stop()

    # ---------------------------------------------------
    # PREDICTION REPORT
    # ---------------------------------------------------
    st.divider()
    st.title("📋 Student Prediction Report")

    if prediction == 1:
        st.error("⚠️ Likely Dropout")
        st.warning(
            "HIGHER PREDICTED DROPOUT RISK — "
            "Further individual student assessment is recommended."
        )

        st.subheader("💡 Suggested Retention Actions")

        actions = [
            "Arrange a student counselling session.",
            "Review tuition fee and financial support requirements.",
            "Discuss attendance and academic difficulties.",
            "Assign a faculty mentor.",
            "Monitor semester performance regularly.",
            "Explore eligible scholarship support."
        ]

        for action in actions:
            st.markdown(f"- {action}")

    else:
        st.success("🎓 Likely Graduate")
        st.success(
            "LOWER PREDICTED DROPOUT RISK — "
            "Continue regular student monitoring."
        )

        st.subheader("💡 Suggested Student Support")

        actions = [
            "Continue academic performance monitoring.",
            "Encourage internships and skill development.",
            "Maintain regular attendance.",
            "Continue faculty mentoring.",
            "Support career and placement preparation."
        ]

        for action in actions:
            st.markdown(f"- {action}")

    # ---------------------------------------------------
    # BOTH OUTCOME PROBABILITIES
    # ---------------------------------------------------
    st.divider()
    st.subheader("📊 Prediction Probability")

    st.caption(
        "The following values show the model's estimated probability "
        "for each possible student outcome."
    )

    prob_col1, prob_col2 = st.columns(2)

    with prob_col1:
        st.metric(
            "🎓 Graduate Probability",
            f"{graduate_probability:.2f}%"
        )
        st.progress(
            int(round(graduate_probability))
        )

    with prob_col2:
        st.metric(
            "⚠️ Dropout Probability",
            f"{dropout_probability:.2f}%"
        )
        st.progress(
            int(round(dropout_probability))
        )

    # ---------------------------------------------------
    # INTERPRETATION
    # ---------------------------------------------------
    st.markdown("""
    <div class="result-card">
        <h3>Understanding the Result</h3>
        <p>
            The model compares the estimated probabilities of the
            Graduate and Dropout outcomes. The outcome with the higher
            predicted probability is displayed as the prediction.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.info(
        "Important: Model probabilities are estimates, not guarantees "
        "of a student's future outcome. This prediction is intended as "
        "a decision-support aid and should not replace individual "
        "assessment, counselling, or institutional support."
    )


# -------------------------------------------------------
# FOOTER
# -------------------------------------------------------
st.divider()

st.markdown("""
<div class="footer">
    <b>Student Dropout Prediction & Retention Analytics</b>
    <br>
    Machine Learning and Business Intelligence Project
</div>
""", unsafe_allow_html=True)
