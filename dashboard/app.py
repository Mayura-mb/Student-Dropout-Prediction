


import streamlit as st
import pandas as pd
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------
st.set_page_config(
    page_title="Student Dropout & Retention Analytics",
    page_icon="🎓",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent
BANNER_PATH = BASE_DIR / "dashboard_banner.png"
DATA_PATH = BASE_DIR / "cleaned_student_data.csv"


# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------
try:
    df = pd.read_csv(DATA_PATH, sep=";")
    df = df.dropna(subset=["target"]).copy()

    total_students = len(df)
    total_dropouts = (df["target"] == "Dropout").sum()

    dropout_rate = (
        round(total_dropouts / total_students * 100, 2)
        if total_students > 0 else 0
    )

except FileNotFoundError:
    total_students = 3630
    dropout_rate = 39.15
    st.warning("Dataset not found. Displaying fallback project figures.")


# --------------------------------------------------
# CUSTOM THEME - SAGE GREEN & WARM YELLOW
# --------------------------------------------------
st.markdown("""
<style>
    .stApp {
        background-color: #F8F7F0;
    }

    .main .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2rem;
        max-width: 1450px;
    }

    [data-testid="stSidebar"] {
        background-color: #E9F0E7;
        border-right: 1px solid #DCE5D8;
    }

    [data-testid="stSidebar"] * {
        color: #355B4A;
    }

    h1, h2, h3 {
        color: #355B4A !important;
    }

    /* Metric cards */
    [data-testid="stMetric"] {
        background: #FFFFFF;
        border: 1px solid #E9E5D6;
        border-top: 4px solid #D6B65C;
        padding: 18px 20px;
        border-radius: 14px;
        box-shadow: 0 3px 12px rgba(70, 90, 65, 0.06);
    }

    [data-testid="stMetricLabel"] {
        color: #718074 !important;
        font-weight: 600;
    }

    [data-testid="stMetricValue"] {
        color: #47745A !important;
        font-weight: 700;
    }

    /* Subtitle */
    .page-subtitle {
        text-align: center;
        color: #788477;
        font-size: 15px;
        line-height: 1.8;
        padding: 12px 10px 18px 10px;
    }

    /* Section headings */
    .section-label {
        color: #355B4A;
        font-size: 23px;
        font-weight: 700;
        margin-top: 15px;
        margin-bottom: 15px;
    }

    /* Module cards */
    .module-card {
        background: #FFFFFF;
        border: 1px solid #E8E5D9;
        border-left: 4px solid #D6B65C;
        border-radius: 15px;
        padding: 23px;
        min-height: 190px;
        margin-bottom: 16px;
        box-shadow: 0 3px 12px rgba(70, 90, 65, 0.05);
    }

    .module-card h3 {
        color: #47745A !important;
        font-size: 19px;
        margin-bottom: 12px;
    }

    .module-card p {
        color: #56675B;
        line-height: 1.8;
        font-size: 14px;
    }

    /* Workflow cards */
    .workflow-step {
        background: #EEF3E9;
        border: 1px solid #DCE5D4;
        border-bottom: 3px solid #D6B65C;
        border-radius: 12px;
        padding: 17px 8px;
        text-align: center;
        color: #476A50;
        font-weight: 650;
        min-height: 65px;
        margin-bottom: 12px;
    }

    /* Objective panel */
    .objective-box {
        background: linear-gradient(
            110deg,
            #EEF3E9,
            #FFF8E6
        );
        border-left: 5px solid #D6B65C;
        padding: 20px 23px;
        border-radius: 10px;
        color: #52675A;
        line-height: 1.8;
    }

    /* Project information */
    .project-info {
        background: #FFFFFF;
        border: 1px solid #E8E5D9;
        border-radius: 14px;
        border-top: 4px solid #8CA88B;
        padding: 20px;
        color: #56675B;
        line-height: 1.8;
        min-height: 260px;
    }

    .project-info h3 {
        color: #47745A !important;
    }

    .footer {
        text-align: center;
        color: #879184;
        padding: 25px 10px 10px 10px;
        font-size: 13px;
    }

    hr {
        border-color: #E5E4D9 !important;
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HERO BANNER
# --------------------------------------------------
if BANNER_PATH.exists():
    st.image(
        str(BANNER_PATH),
        use_container_width=True
    )
else:
    st.warning(
        "Banner image not found. Keep dashboard_banner.png "
        "inside the main project folder."
    )

st.markdown("""
<div class="page-subtitle">
    <b>Predict • Analyze • Support • Retain</b>
    <br>
    A machine learning and business intelligence platform
    for student dropout analysis and retention support.
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# PROJECT HIGHLIGHTS
# --------------------------------------------------
st.markdown(
    '<div class="section-label">📌 Project at a Glance</div>',
    unsafe_allow_html=True
)

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("👨‍🎓 Total Students", f"{total_students:,}")

with c2:
    st.metric("🎯 Model Accuracy", "91.32%")

with c3:
    st.metric("📉 Dropout Rate", f"{dropout_rate}%")

with c4:
    st.metric("🤖 ML Algorithm", "Random Forest")


st.markdown("---")


# --------------------------------------------------
# PROJECT OVERVIEW
# --------------------------------------------------
st.markdown(
    '<div class="section-label">📖 Project Overview</div>',
    unsafe_allow_html=True
)

left, right = st.columns([1.8, 1])

with left:
    st.markdown("""
    This project combines **Machine Learning** and
    **Business Intelligence** to identify students who may be
    at risk of dropping out.

    The platform provides insights into student academic performance,
    demographics and other factors associated with dropout.

    **Key objectives:**

    - Predict student dropout risk.
    - Monitor academic performance.
    - Analyze student demographics.
    - Identify factors associated with dropout.
    - Support data-driven decision-making.
    - Recommend student retention strategies.
    """)

with right:
    st.markdown("""
    <div class="project-info">
        <h3>📊 Project Information</h3>
        <b>Dataset:</b> Student Academic Dataset<br><br>
        <b>Features:</b> 36<br><br>
        <b>Prediction Classes:</b> 2<br><br>
        <b>Algorithm:</b> Random Forest<br><br>
        <b>Framework:</b> Streamlit
    </div>
    """, unsafe_allow_html=True)


st.markdown("---")


# --------------------------------------------------
# PROJECT WORKFLOW
# --------------------------------------------------
st.markdown(
    '<div class="section-label">🔄 Project Workflow</div>',
    unsafe_allow_html=True
)

workflow_steps = [
    "📁 Dataset",
    "🧹 Data Cleaning",
    "📊 Data Analysis",
    "🤖 Model Training",
    "🎯 Prediction",
    "📈 Dashboard",
    "💡 Recommendations"
]

for start in range(0, len(workflow_steps), 4):
    cols = st.columns(4)

    for col, step in zip(cols, workflow_steps[start:start + 4]):
        with col:
            st.markdown(
                f'<div class="workflow-step">{step}</div>',
                unsafe_allow_html=True
            )


st.markdown("---")


# --------------------------------------------------
# APPLICATION MODULES
# --------------------------------------------------
st.markdown(
    '<div class="section-label">📂 Application Modules</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="module-card">
        <h3>📊 Student Analytics Dashboard</h3>
        <p>
            • Student statistics and KPIs<br>
            • Dropout analysis<br>
            • Scholarship analysis<br>
            • Interactive visualizations
        </p>
    </div>

    <div class="module-card">
        <h3>🎯 Dropout Prediction</h3>
        <p>
            • Student input form<br>
            • Dropout prediction<br>
            • Risk probability<br>
            • Personalized recommendations
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="module-card">
        <h3>📈 Model Performance</h3>
        <p>
            • Accuracy, precision, recall and F1 score<br>
            • Confusion matrix<br>
            • Feature importance<br>
            • Model evaluation
        </p>
    </div>

    <div class="module-card">
        <h3>💡 Student Retention Recommendations</h3>
        <p>
            • Risk-based intervention strategies<br>
            • Academic support<br>
            • Financial assistance suggestions<br>
            • Institutional recommendations
        </p>
    </div>
    """, unsafe_allow_html=True)


st.markdown("---")


# --------------------------------------------------
# PROJECT OBJECTIVE
# --------------------------------------------------
st.markdown(
    '<div class="section-label">🎯 Project Objective</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="objective-box">
    The main objective is to support educational institutions
    in identifying students who may need additional assistance
    and encourage timely, data-informed interventions that can
    improve student retention.
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------
st.markdown("""
<div class="footer">
    <b>Student Dropout Prediction & Retention Analytics</b>
    <br>
    Machine Learning and Business Intelligence Project
</div>
""", unsafe_allow_html=True)
