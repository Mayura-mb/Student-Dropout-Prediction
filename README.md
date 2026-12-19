# Student Dropout Prediction & Retention Analytics

## Project Overview

Student Dropout Prediction & Retention Analytics is a data science project that uses machine learning and data analytics to identify students who may be at risk of dropping out of higher education.

The project analyzes student academic, demographic, financial, and enrollment-related information to predict student outcomes and generate insights that can help educational institutions improve student retention.

## Problem Statement

Student dropout is a major challenge for educational institutions. Identifying students at risk at an early stage can help institutions provide timely academic guidance, financial assistance, and other support.

This project aims to build a machine learning model that predicts whether a student is likely to graduate or drop out and provides analytical insights through interactive dashboards.

## Objectives

- Analyze student academic and demographic data.
- Clean and prepare the dataset for analysis.
- Perform SQL-based data analysis.
- Identify factors associated with student dropout.
- Build and evaluate machine learning classification models.
- Develop an interactive Streamlit dashboard for predictions and insights.
- Create a Power BI report for visual analytics and decision support.

## Dataset

The project uses a student performance dataset containing 4,424 records and 37 columns.

**Dataset Summary:**

- Original records: 4,424
- Records used for binary classification: 3,630
- Graduate students: 2,209
- Dropout students: 1,421
- Enrolled students: 794 (excluded from binary classification)

The final dataset contains two target classes:

- Graduate
- Dropout

## Technologies Used

- **Programming Language:** Python
- **Data Analysis:** Pandas, NumPy
- **Machine Learning:** Scikit-learn
- **Database:** MySQL
- **Data Visualization:** Matplotlib, Plotly
- **Interactive Dashboard:** Streamlit
- **Business Intelligence:** Power BI
- **Development Tools:** VS Code, Google Colab, MySQL Workbench

## Project Workflow

1. **Data Collection:** Load the student dataset.
2. **Data Cleaning:** Prepare the data and select Graduate and Dropout records for binary classification.
3. **SQL Analysis:** Perform data validation, quality checks, and exploratory queries using MySQL.
4. **Exploratory Data Analysis:** Analyze student characteristics and patterns associated with dropout.
5. **Model Development:** Train and compare machine learning classification algorithms.
6. **Model Evaluation:** Evaluate models using accuracy, precision, recall, F1-score, and ROC-AUC.
7. **Dashboard Development:** Build an interactive Streamlit application and a Power BI report.

## Machine Learning Models

The following classification algorithms were evaluated:

- Logistic Regression
- Decision Tree
- Random Forest
- Tuned Random Forest

**Selected Model:** Random Forest Classifier

### Model Performance

| Metric | Score |
|---|---:|
| Accuracy | 91.32% |
| Precision (Dropout) | 94.38% |
| Recall (Dropout) | 82.75% |
| F1-Score (Dropout) | 88.18% |
| ROC-AUC | 95.35% |

The Random Forest model achieved an accuracy of 91.32% on the held-out test dataset.

## Screenshots

### Streamlit Home Dashboard
![Home Dashboard](screenshots/home_dashboard.png)

### Prediction
![Prediction](screenshots/prediction.png)

### Model Performance
![Model Performance](screenshots/model_performance.png)

### Power BI Dashboard
![Power BI Dashboard](screenshots/powerbi_dashboard.png)

### Power BI Analysis
![Power BI Analysis](screenshots/powerbi_analysis.png)

## Streamlit Dashboard

The project includes an interactive Streamlit application with five sections:

1. **Home:** Project introduction and overview.
2. **Dashboard:** Visual analysis of student data and dropout patterns.
3. **Prediction:** Predicts the likely outcome based on student input details.
4. **Model Performance:** Displays evaluation metrics, confusion matrix, and feature importance.
5. **Recommendations:** Presents insights and suggestions to support student retention.

## Power BI Report

The Power BI report contains two pages:

### 1. Dashboard

Displays key performance indicators and student dropout patterns, including:

- Total students
- Total dropouts
- Total graduates
- Overall dropout rate
- Dropout distribution by age
- Top courses by dropout count
- Dropout distribution by gender
- Scholarship status analysis

### 2. Detailed Analysis

Explores dropout rates across:

- Tuition fee payment status
- Admission grade ranges
- Attendance type
- Scholarship status
- Student academic performance

## SQL Analysis

SQL scripts are organized into five files:

1. `01_database_setup.sql`
2. `02_data_import_and_validation.sql`
3. `03_data_quality_checks.sql`
4. `04_sql_analysis.sql`
5. `05_advanced_sql.sql`

These scripts cover:

- Database creation and setup
- Data import and validation
- Missing value and duplicate checks
- Exploratory data analysis
- CASE statements
- Subqueries
- Common Table Expressions (CTEs)
- Window functions

## How to Run the Streamlit Dashboard

Follow these steps to run the project locally.

### Step 1: Clone or Download the Repository

Download the project repository and open the project folder in VS Code.

### Step 2: Install Required Libraries

Open the VS Code terminal and run:

```bash
pip install -r requirements.txt
```

### Step 3: Run the Streamlit Application

In the terminal, execute:

```bash
streamlit run dashboard/app.py
```

### Step 4: Open the Dashboard

Streamlit will display a local URL in the terminal. Open that URL in your browser to access the dashboard.

## Key Insights

The analysis identified several factors associated with higher dropout rates:

- Students whose tuition fees were not up to date had a dropout rate of 94.03%, compared with 30.66% for students whose fees were up to date.
- Students without scholarships had a dropout rate of 48.37%, compared with 13.83% for scholarship holders.
- Students attending evening classes had a dropout rate of 50.74%, compared with 37.68% for daytime students.
- Students with admission grades below 100 had a dropout rate of 65.85%.

These findings represent patterns in the analyzed dataset and do not establish that any individual factor causes dropout.

## Future Enhancements

- Deploy the Streamlit dashboard online.
- Improve the prediction model with additional evaluation and validation.
- Add early-warning alerts for students identified as potentially at risk.
- Explore additional student support and retention strategies.

## Disclaimer

This project is developed for educational and analytical purposes. Predictions should be treated as decision-support information, not as definitive judgments about individual students.