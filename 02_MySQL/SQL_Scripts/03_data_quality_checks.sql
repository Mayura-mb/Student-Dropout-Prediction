
USE student_retention;

-- Check for missing values
SELECT
    SUM(marital_status IS NULL) AS marital_status_nulls,
    SUM(application_mode IS NULL) AS application_mode_nulls,
    SUM(previous_qualification_grade IS NULL) AS previous_qualification_grade_nulls,
    SUM(admission_grade IS NULL) AS admission_grade_nulls,
    SUM(curricular_units_1st_sem_grade IS NULL) AS first_sem_grade_nulls,
    SUM(curricular_units_2nd_sem_grade IS NULL) AS second_sem_grade_nulls,
    SUM(target IS NULL) AS target_nulls
FROM raw_student_data_corrected;

-- Check for duplicate records
SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT CONCAT_WS('|',
        marital_status,
        application_mode,
        application_order,
        course,
        daytime_evening_attendance,
        previous_qualification,
        previous_qualification_grade,
        nationality,
        mother_qualification,
        father_qualification,
        mother_occupation,
        father_occupation,
        admission_grade,
        displaced,
        educational_special_needs,
        debtor,
        tuition_fees_up_to_date,
        gender,
        scholarship_holder,
        age_at_enrollment,
        international_student,
        curricular_units_1st_sem_credited,
        curricular_units_1st_sem_enrolled,
        curricular_units_1st_sem_evaluations,
        curricular_units_1st_sem_approved,
        curricular_units_1st_sem_grade,
        curricular_units_1st_sem_without_evaluations,
        curricular_units_2nd_sem_credited,
        curricular_units_2nd_sem_enrolled,
        curricular_units_2nd_sem_evaluations,
        curricular_units_2nd_sem_approved,
        curricular_units_2nd_sem_grade,
        curricular_units_2nd_sem_without_evaluations,
        unemployment_rate,
        inflation_rate,
        gdp,
        target
    )) AS unique_rows
FROM raw_student_data_corrected;

-- Display target class distribution
SELECT
    target,
    COUNT(*) AS students,
    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*) FROM raw_student_data_corrected),
        2
    ) AS percentage
FROM raw_student_data_corrected
GROUP BY target;

-- Course-wise dropout analysis
SELECT
    course,
    COUNT(*) AS total_students,
    SUM(CASE WHEN target = 'Dropout' THEN 1 ELSE 0 END) AS dropout_students,
    ROUND(
        SUM(CASE WHEN target = 'Dropout' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*),
        2
    ) AS dropout_rate
FROM raw_student_data_corrected
GROUP BY course
ORDER BY dropout_rate DESC;

-- Average admission grade by student outcome
SELECT
    target,
    ROUND(AVG(admission_grade), 2) AS average_admission_grade
FROM raw_student_data_corrected
GROUP BY target;

-- Calculate the percentage of students with and without scholarships
SELECT
    scholarship_holder,
    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*) FROM raw_student_data_corrected),
        2
    ) AS percentage
FROM raw_student_data_corrected
GROUP BY scholarship_holder;
