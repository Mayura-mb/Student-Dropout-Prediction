

import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# -------------------------------------------------------
# PAGE CONFIGURATION
# -------------------------------------------------------
st.set_page_config(
    page_title="Student Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# -------------------------------------------------------
# THEME STYLING
# -------------------------------------------------------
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

    [data-testid="stMetric"] {
        background: #FFFFFF;
        border: 1px solid #E9E5D6;
        border-top: 4px solid #D6B65C;
        padding: 20px;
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

    .page-subtitle {
        color: #788477;
        font-size: 15px;
        margin-top: -10px;
        margin-bottom: 22px;
    }

    .insight-card {
        background: #FFFFFF;
        border: 1px solid #E8E5D9;
        border-left: 5px solid #D6B65C;
        border-radius: 12px;
        padding: 17px 20px;
        margin-bottom: 12px;
        color: #56675B;
        line-height: 1.7;
    }

    .summary-card {
        background: #EEF3E9;
        border: 1px solid #DCE5D4;
        border-bottom: 4px solid #D6B65C;
        padding: 20px;
        border-radius: 12px;
        text-align: center;
    }

    .summary-card h3 {
        color: #47745A !important;
        margin-bottom: 5px;
        font-size: 30px;
    }

    .summary-card p {
        color: #68796A;
        margin: 0;
    }

    hr {
        border-color: #E5E4D9 !important;
    }
</style>
""", unsafe_allow_html=True)


# -------------------------------------------------------
# LOAD DATA
# -------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "cleaned_student_data.csv"

try:
    df = pd.read_csv(DATA_PATH, sep=";")
except FileNotFoundError:
    st.error("Dataset not found. Please check cleaned_student_data.csv.")
    st.stop()

required_columns = ["target", "scholarship_holder"]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    st.error(f"Missing required columns: {missing_columns}")
    st.stop()

df = df.dropna(subset=["target"]).copy()


# -------------------------------------------------------
# CALCULATIONS
# -------------------------------------------------------
total_students = len(df)

total_dropouts = (df["target"] == "Dropout").sum()
total_graduates = (df["target"] == "Graduate").sum()

dropout_rate = (
    round((total_dropouts / total_students) * 100, 2)
    if total_students > 0 else 0
)

graduate_rate = (
    round((total_graduates / total_students) * 100, 2)
    if total_students > 0 else 0
)


# -------------------------------------------------------
# PAGE HEADER
# -------------------------------------------------------
st.title("📊 Student Analytics Dashboard")

st.markdown("""
<div class="page-subtitle">
Explore student statistics, academic outcomes and scholarship distribution
to understand patterns related to student retention.
</div>
""", unsafe_allow_html=True)

st.markdown("---")


# -------------------------------------------------------
# KPI CARDS
# -------------------------------------------------------
st.subheader("📌 Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("👨‍🎓 Total Students", f"{total_students:,}")

with col2:
    st.metric("❌ Dropouts", f"{total_dropouts:,}")

with col3:
    st.metric("🎓 Graduates", f"{total_graduates:,}")

with col4:
    st.metric("📉 Dropout Rate", f"{dropout_rate}%")


st.markdown("---")


# -------------------------------------------------------
# STUDENT STATUS DISTRIBUTION
# -------------------------------------------------------
st.subheader("🎯 Student Academic Outcomes")

left, right = st.columns(2)


# ------------------ STUDENT STATUS DONUT ------------------
with left:
    st.markdown("#### Student Status Distribution")

    status = (
        df["target"]
        .value_counts()
        .rename_axis("Status")
        .reset_index(name="Count")
    )

    status_colors = {
        "Graduate": "#6D9B78",
        "Dropout": "#D98272",
        "Enrolled": "#D8B75D"
    }

    fig1 = px.pie(
        status,
        names="Status",
        values="Count",
        hole=0.62,
        color="Status",
        color_discrete_map=status_colors
    )

    fig1.update_traces(
        textposition="inside",
        textinfo="percent+label",
        marker=dict(
            line=dict(color="#FFFFFF", width=3)
        )
    )

    fig1.update_layout(
        height=390,
        showlegend=True,
        legend_title_text="Student Status",
        margin=dict(t=25, b=20, l=20, r=20),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#56675B", size=13)
    )

    st.plotly_chart(fig1, use_container_width=True)


# ------------------ SCHOLARSHIP DISTRIBUTION ------------------
with right:
    st.markdown("#### Scholarship Distribution")

    scholarship = (
        df["scholarship_holder"]
        .value_counts()
        .rename_axis("Scholarship")
        .reset_index(name="Count")
    )

    scholarship["Scholarship"] = (
        scholarship["Scholarship"]
        .astype(str)
        .replace({
            "1": "Scholarship Holder",
            "0": "No Scholarship",
            "1.0": "Scholarship Holder",
            "0.0": "No Scholarship",
            "True": "Scholarship Holder",
            "False": "No Scholarship"
        })
    )

    scholarship_colors = {
        "Scholarship Holder": "#D2AE50",
        "No Scholarship": "#789B7D"
    }

    fig2 = px.bar(
        scholarship,
        x="Scholarship",
        y="Count",
        color="Scholarship",
        text="Count",
        color_discrete_map=scholarship_colors
    )

    fig2.update_traces(
        textposition="outside",
        marker_line_width=0,
        textfont=dict(color="#56675B", size=13)
    )

    fig2.update_layout(
        height=390,
        showlegend=False,
        xaxis_title="",
        yaxis_title="Number of Students",
        margin=dict(t=35, b=30, l=20, r=20),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#56675B", size=13),
        yaxis=dict(
            showgrid=True,
            gridcolor="#E9E8DF",
            zeroline=False
        )
    )

    st.plotly_chart(fig2, use_container_width=True)


st.markdown("---")


# -------------------------------------------------------
# STUDENT STATUS SUMMARY
# -------------------------------------------------------
st.subheader("📋 Student Outcome Summary")

summary_col1, summary_col2 = st.columns(2)

with summary_col1:
    st.markdown(f"""
    <div class="summary-card">
        <h3>{graduate_rate}%</h3>
        <p>Graduate Percentage</p>
        <p><b>{total_graduates:,}</b> students</p>
    </div>
    """, unsafe_allow_html=True)

with summary_col2:
    st.markdown(f"""
    <div class="summary-card">
        <h3>{dropout_rate}%</h3>
        <p>Dropout Percentage</p>
        <p><b>{total_dropouts:,}</b> students</p>
    </div>
    """, unsafe_allow_html=True)


st.markdown("---")


# -------------------------------------------------------
# QUICK INSIGHTS
# -------------------------------------------------------
st.subheader("💡 Quick Insights")

st.markdown(f"""
<div class="insight-card">
    <b>📊 Student Population:</b>
    The dataset contains {total_students:,} student records.
</div>

<div class="insight-card">
    <b>📉 Dropout Observation:</b>
    {total_dropouts:,} students are classified as Dropout,
    representing {dropout_rate}% of the dataset.
</div>

<div class="insight-card">
    <b>🎓 Graduate Observation:</b>
    {total_graduates:,} students are classified as Graduate,
    representing {graduate_rate}% of the dataset.
</div>

<div class="insight-card">
    <b>🎯 Next Step:</b>
    Use the Prediction module to assess individual student
    risk and explore possible retention interventions.
</div>
""", unsafe_allow_html=True)


# -------------------------------------------------------
# FOOTER
# -------------------------------------------------------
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
