
import streamlit as st

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------
st.set_page_config(
    page_title="Student Retention Recommendations",
    page_icon="💡",
    layout="wide"
)

# --------------------------------------------------
# THEME STYLING
# --------------------------------------------------
st.markdown("""
<style>
    .stApp {
        background-color: #F8F7F0;
    }

    .main .block-container {
        padding-top: 1.5rem;
        max-width: 1450px;
    }

    [data-testid="stSidebar"] {
        background-color: #E9F0E7;
        border-right: 1px solid #DCE5D8;
    }

    [data-testid="stSidebar"] * {
        color: #355B4A;
    }

    h1, h2, h3, h4 {
        color: #355B4A !important;
    }

    .page-subtitle {
        color: #788477;
        font-size: 15px;
        margin-top: -8px;
        margin-bottom: 22px;
    }

    .recommendation-card {
        background: #FFFFFF;
        border: 1px solid #E8E5D9;
        border-left: 5px solid #D6B65C;
        border-radius: 12px;
        padding: 18px 20px;
        margin-bottom: 14px;
        color: #56675B;
        line-height: 1.7;
    }

    .support-card {
        background: #EEF3E9;
        border: 1px solid #DCE5D4;
        border-radius: 12px;
        padding: 20px;
        min-height: 210px;
        color: #56675B;
        line-height: 1.8;
    }

    .support-card h3 {
        color: #47745A !important;
    }

    [data-testid="stMetric"] {
        background: #FFFFFF;
        border: 1px solid #E9E5D6;
        border-top: 4px solid #D6B65C;
        padding: 18px;
        border-radius: 14px;
    }

    [data-testid="stCheckbox"] {
        background: #FFFFFF;
        border: 1px solid #E8E5D9;
        border-radius: 9px;
        padding: 10px 14px;
        margin-bottom: 8px;
    }

    div[data-testid="stExpander"] {
        background: #FFFFFF;
        border: 1px solid #E8E5D9;
        border-radius: 10px;
        margin-bottom: 10px;
    }

    hr {
        border-color: #E5E4D9 !important;
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------
st.title("💡 Student Retention Recommendations")

st.markdown("""
<div class="page-subtitle">
Personalized intervention strategies and institutional actions
to support students and reduce dropout risk.
</div>
""", unsafe_allow_html=True)

st.markdown("---")


# --------------------------------------------------
# RISK-BASED RECOMMENDATIONS
# --------------------------------------------------
st.subheader("🎯 Risk-Based Intervention Strategies")

high, medium, low = st.tabs([
    "🔴 High Risk",
    "🟡 Medium Risk",
    "🟢 Low Risk"
])

with high:
    st.error("**Priority: Immediate intervention required**")

    st.markdown("### Recommended Actions")

    st.markdown("""
    1. Arrange individual academic counselling.
    2. Review attendance and academic progress.
    3. Identify financial difficulties and assess scholarship eligibility.
    4. Assign a faculty mentor.
    5. Arrange additional academic support.
    6. Schedule weekly progress reviews.
    """)

    st.info(
        "Goal: Identify the main difficulties affecting the student "
        "and provide timely support."
    )

with medium:
    st.warning("**Priority: Regular monitoring required**")

    st.markdown("### Recommended Actions")

    st.markdown("""
    1. Conduct monthly counselling sessions.
    2. Monitor semester grades and attendance.
    3. Provide subject-specific academic support.
    4. Encourage faculty mentor interaction.
    5. Provide career guidance and motivation.
    """)

    st.info(
        "Goal: Prevent students from moving into the high-risk category."
    )

with low:
    st.success("**Priority: Continue student development**")

    st.markdown("### Recommended Actions")

    st.markdown("""
    1. Encourage internships and practical projects.
    2. Promote technical and professional skill development.
    3. Provide leadership opportunities.
    4. Encourage research and extracurricular activities.
    5. Support placement preparation.
    """)

    st.info(
        "Goal: Maintain academic engagement and encourage student growth."
    )

st.markdown("---")


# --------------------------------------------------
# MODEL-BASED INSIGHTS
# --------------------------------------------------
st.subheader("📊 Recommendations Based on Model Insights")

st.markdown("""
The Random Forest model identifies academic performance and
financial indicators among its important predictive features.
The following institutional actions are suggested in response.
""")

recommendations = [
    (
        "📚 Semester Academic Performance",
        "Monitor semester-wise approved subjects, grades, and evaluations. "
        "Provide remedial classes and academic counselling where needed."
    ),
    (
        "💰 Tuition Fee Status",
        "Identify students with outstanding fees early and provide "
        "information about scholarships, financial aid, and payment support."
    ),
    (
        "🎓 Admission Grade",
        "Identify students who may need additional academic support "
        "during their transition into higher education."
    ),
    (
        "📅 Academic Evaluations",
        "Track participation in academic evaluations and follow up "
        "with students who show declining engagement."
    ),
    (
        "👥 Age at Enrollment",
        "Provide suitable academic guidance and mentoring based on "
        "individual student circumstances."
    )
]

for title, description in recommendations:
    with st.expander(title):
        st.write(description)

st.markdown("---")


# --------------------------------------------------
# INSTITUTIONAL RECOMMENDATIONS
# --------------------------------------------------
st.subheader("🏫 Institutional Recommendations")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="support-card">
        <h3>📚 Academic Support</h3>
        <ul>
            <li>Establish faculty mentoring programs.</li>
            <li>Conduct regular academic progress reviews.</li>
            <li>Organize remedial classes.</li>
            <li>Monitor attendance and evaluation participation.</li>
            <li>Provide career guidance sessions.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="support-card">
        <h3>💚 Student Welfare</h3>
        <ul>
            <li>Improve scholarship awareness.</li>
            <li>Provide financial counselling.</li>
            <li>Offer psychological counselling support.</li>
            <li>Encourage student engagement activities.</li>
            <li>Develop an early-warning intervention system.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")


# --------------------------------------------------
# STUDENT INTERVENTION CHECKLIST
# --------------------------------------------------
st.subheader("✅ Student Intervention Checklist")

st.caption(
    "Use this checklist as a suggested follow-up plan for student support."
)

tasks = [
    "Review the student's academic performance",
    "Check attendance and evaluation participation",
    "Discuss financial or scholarship-related difficulties",
    "Assign a faculty mentor",
    "Arrange counselling or academic support",
    "Schedule a follow-up review"
]

for task in tasks:
    st.checkbox(task, key=f"intervention_{task}")

st.markdown("---")


# --------------------------------------------------
# DISCLAIMER
# --------------------------------------------------
st.info("""
**Important Note:** These recommendations are suggested intervention
strategies. Model predictions should support, not replace, individual
student assessment and institutional decision-making.
""")


# --------------------------------------------------
# FOOTER
# --------------------------------------------------
st.markdown("---")

st.markdown("""
<div style="
    text-align:center;
    color:#879184;
    padding:18px;
    font-size:13px;">
    Student Dropout Prediction & Retention Analytics
    <br>
    Machine Learning and Business Intelligence Project
</div>
""", unsafe_allow_html=True)
