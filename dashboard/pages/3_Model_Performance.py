import streamlit as st
import pandas as pd
import joblib
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
    roc_auc_score,
)

# ---------------------------------------------------------
# Page setup and project paths
# ---------------------------------------------------------
st.set_page_config(page_title="Model Performance", page_icon="📊", layout="wide")

BASE_DIR = Path(__file__).resolve().parents[1]
MODEL_PATH = BASE_DIR / "student_dropout_model.pkl"
TEST_DATA_PATH = BASE_DIR / "model_test_data.csv"

# ---------------------------------------------------------
# Styling - consistent with the existing sage/cream theme
# ---------------------------------------------------------
st.markdown(
    """
    <style>
    .stApp { background-color: #faf9f3; }
    h1, h2, h3 { color: #365b46; }
    div[data-testid="stMetric"] {
        background: #ffffff;
        border: 1px solid #e9e5d8;
        padding: 16px;
        border-radius: 15px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("📊 Model Performance")
st.caption("Evaluation of the saved Random Forest model on the original held-out Colab test set.")

# ---------------------------------------------------------
# Check required files
# ---------------------------------------------------------
if not MODEL_PATH.exists():
    st.error(f"Model file not found: {MODEL_PATH}")
    st.stop()

if not TEST_DATA_PATH.exists():
    st.error(f"Test dataset not found: {TEST_DATA_PATH}")
    st.info("Place model_test_data.csv in the dashboard folder, beside student_dropout_model.pkl.")
    st.stop()

# ---------------------------------------------------------
# Load model and exact test records
# ---------------------------------------------------------
@st.cache_data(show_spinner=False)
def load_test_data(path_string, modified_time):
    return pd.read_csv(path_string)

@st.cache_resource(show_spinner=False)
def load_model(path_string, modified_time):
    return joblib.load(path_string)

model = load_model(str(MODEL_PATH), MODEL_PATH.stat().st_mtime)
test_df = load_test_data(str(TEST_DATA_PATH), TEST_DATA_PATH.stat().st_mtime)

# Target column saved from Colab
if "Target" not in test_df.columns:
    st.error("The file model_test_data.csv must contain a column named 'Target'.")
    st.stop()

expected_features = list(model.feature_names_in_)
missing_features = [col for col in expected_features if col not in test_df.columns]
extra_features = [col for col in test_df.columns if col not in expected_features and col != "Target"]

if missing_features:
    st.error(f"Missing model features in test CSV: {missing_features}")
    st.stop()

if extra_features:
    st.warning(f"Extra columns ignored: {extra_features}")

# Keep exactly the same feature order used when the model was trained
X_test = test_df[expected_features].copy()
y_raw = test_df["Target"].copy()

# Colab export normally stores Target as 0/1. This also accepts text labels.
if pd.api.types.is_numeric_dtype(y_raw):
    y_test = y_raw.astype(int)
else:
    target_map = {"Graduate": 0, "Dropout": 1}
    y_test = y_raw.astype(str).str.strip().map(target_map)
    if y_test.isna().any():
        st.error("Target contains values other than 0, 1, Graduate, or Dropout.")
        st.stop()
    y_test = y_test.astype(int)

if set(y_test.unique()) - {0, 1}:
    st.error("Target must use 0 = Graduate and 1 = Dropout.")
    st.stop()

# ---------------------------------------------------------
# Evaluate - no new train/test split is performed here
# ---------------------------------------------------------
y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred, pos_label=1, zero_division=0)
recall = recall_score(y_test, y_pred, pos_label=1, zero_division=0)
f1 = f1_score(y_test, y_pred, pos_label=1, zero_division=0)
cm = confusion_matrix(y_test, y_pred, labels=[0, 1])

# ---------------------------------------------------------
# Metric cards
# ---------------------------------------------------------
st.subheader("Evaluation Metrics")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Accuracy", f"{accuracy * 100:.2f}%")
c2.metric("Precision (Dropout)", f"{precision * 100:.2f}%")
c3.metric("Recall (Dropout)", f"{recall * 100:.2f}%")
c4.metric("F1-score (Dropout)", f"{f1 * 100:.2f}%")

st.caption(
    "Precision, recall and F1-score use Dropout (class 1) as the positive class. "
    "This is important because identifying students at risk of dropping out is the project's main objective."
)

# ---------------------------------------------------------
# Confusion matrix
# ---------------------------------------------------------
st.subheader("🟪 Confusion Matrix")
fig, ax = plt.subplots(figsize=(7, 5))
image = ax.imshow(cm, interpolation="nearest", cmap="YlGn")
ax.figure.colorbar(image, ax=ax)
ax.set(
    xticks=np.arange(2),
    yticks=np.arange(2),
    xticklabels=["Predicted Graduate", "Predicted Dropout"],
    yticklabels=["Actual Graduate", "Actual Dropout"],
    ylabel="Actual class",
    xlabel="Predicted class",
)
plt.setp(ax.get_xticklabels(), rotation=0, ha="center")
threshold = cm.max() / 2.0 if cm.size else 0
for i in range(cm.shape[0]):
    for j in range(cm.shape[1]):
        ax.text(
            j, i, format(cm[i, j], "d"),
            ha="center", va="center",
            color="white" if cm[i, j] > threshold else "black",
            fontsize=12,
        )
fig.tight_layout()
st.pyplot(fig)
plt.close(fig)

st.markdown(
    """
    **How to read this matrix:**
    - Top-left: Graduate students correctly predicted as Graduate.
    - Top-right: Graduate students incorrectly flagged as Dropout.
    - Bottom-left: Dropout students missed by the model.
    - Bottom-right: Dropout students correctly identified.
    """
)

# ---------------------------------------------------------
# Classification report
# ---------------------------------------------------------
st.subheader("Classification Report")
report = classification_report(
    y_test,
    y_pred,
    labels=[0, 1],
    target_names=["Graduate", "Dropout"],
    output_dict=True,
    zero_division=0,
)
report_df = pd.DataFrame(report).transpose()
st.dataframe(report_df.round(4), use_container_width=True)

# ---------------------------------------------------------
# Feature importance
# ---------------------------------------------------------
if hasattr(model, "feature_importances_"):
    st.subheader("Top 10 Important Features")
    importance_df = pd.DataFrame(
        {"Feature": expected_features, "Importance": model.feature_importances_}
    ).sort_values("Importance", ascending=False).head(10)
    importance_df = importance_df.sort_values("Importance", ascending=True)
    fig2, ax2 = plt.subplots(figsize=(9, 5))
    ax2.barh(importance_df["Feature"], importance_df["Importance"])
    ax2.set_xlabel("Feature importance")
    ax2.set_ylabel("Feature")
    fig2.tight_layout()
    st.pyplot(fig2)
    plt.close(fig2)

# ---------------------------------------------------------
# Evaluation details
# ---------------------------------------------------------
with st.expander("Evaluation details"):
    st.write(f"**Model file:** `{MODEL_PATH}`")
    st.write(f"**Test data file:** `{TEST_DATA_PATH}`")
    st.write(f"**Test dataset shape:** `{test_df.shape}`")
    st.write(f"**Number of model features:** `{len(expected_features)}`")
    st.write(f"**Missing model features:** `{missing_features}`")
    st.write(f"**Extra dataset features (excluding target):** `{extra_features}`")
    st.write(f"**Model classes:** `{model.classes_.tolist()}`")
    st.write(f"**Test set size:** `{len(test_df)}`")
    st.write("**Evaluation method:** Exact held-out test records exported from Colab; no additional train/test split.")
    st.write("**Confusion matrix order:** `[[Graduate correct, Graduate flagged], [Dropout missed, Dropout identified]]`")

st.success("Evaluation completed using the same held-out test records exported from Colab.")
