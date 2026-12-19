
USE student_retention;

-- =====================================================
-- 04: STUDENT DROPOUT DATA ANALYSIS
-- Project: Student Dropout Prediction & Retention Analytics
-- =====================================================


-- =====================================================
-- SECTION 1: DATASET OVERVIEW
-- =====================================================

-- 1.1 Total records in the raw dataset
SELECT COUNT(*) AS raw_records
FROM raw_student_data_corrected;

-- 1.2 Total records in the cleaned dataset
SELECT COUNT(*) AS cleaned_records
FROM cleaned_student_data_corrected;


-- =====================================================
-- SECTION 2: TARGET DISTRIBUTION
-- =====================================================

-- 2.1 Number of students in each target category
SELECT
    target,
    COUNT(*) AS total_students
FROM cleaned_student_data_corrected
GROUP BY target;

-- 2.2 Target distribution in percentage
SELECT
    target,
    COUNT(*) AS total_students,
    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*) FROM cleaned_student_data_corrected),
        2
    ) AS percentage
FROM cleaned_student_data_corrected
GROUP BY target;


-- =====================================================
-- SECTION 3: DATA QUALITY VALIDATION
-- =====================================================

-- 3.1 Check for missing values across all 37 columns
SELECT
    COUNT(*) AS total_records,
    SUM(
        CASE WHEN
            marital_status IS NULL OR
            application_mode IS NULL OR
            application_order IS NULL OR
            course IS NULL OR
            daytime_evening_attendance IS NULL OR
            previous_qualification IS NULL OR
            previous_qualification_grade IS NULL OR
            nationality IS NULL OR
            mother_qualification IS NULL OR
            father_qualification IS NULL OR
            mother_occupation IS NULL OR
            father_occupation IS NULL OR
            admission_grade IS NULL OR
            displaced IS NULL OR
            educational_special_needs IS NULL OR
            debtor IS NULL OR
            tuition_fees_up_to_date IS NULL OR
            gender IS NULL OR
            scholarship_holder IS NULL OR
            age_at_enrollment IS NULL OR
            international_student IS NULL OR
            curricular_units_1st_sem_credited IS NULL OR
            curricular_units_1st_sem_enrolled IS NULL OR
            curricular_units_1st_sem_evaluations IS NULL OR
            curricular_units_1st_sem_approved IS NULL OR
            curricular_units_1st_sem_grade IS NULL OR
            curricular_units_1st_sem_without_evaluations IS NULL OR
            curricular_units_2nd_sem_credited IS NULL OR
            curricular_units_2nd_sem_enrolled IS NULL OR
            curricular_units_2nd_sem_evaluations IS NULL OR
            curricular_units_2nd_sem_approved IS NULL OR
            curricular_units_2nd_sem_grade IS NULL OR
            curricular_units_2nd_sem_without_evaluations IS NULL OR
            unemployment_rate IS NULL OR
            inflation_rate IS NULL OR
            gdp IS NULL OR
            target IS NULL
        THEN 1 ELSE 0 END
    ) AS rows_with_missing_values
FROM cleaned_student_data_corrected;


-- 3.2 Check for duplicate records
-- Expected result: No rows

SELECT
    COUNT(*) AS duplicate_occurrences
FROM cleaned_student_data_corrected
GROUP BY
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
HAVING COUNT(*) > 1;


-- =====================================================
-- SECTION 4: OVERALL DROPOUT ANALYSIS
-- =====================================================

-- 4.1 Calculate the overall dropout rate
SELECT
    COUNT(*) AS total_students,
    SUM(CASE WHEN target = 'Dropout' THEN 1 ELSE 0 END)
        AS total_dropouts,
    ROUND(
        SUM(CASE WHEN target = 'Dropout' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*),
        2
    ) AS dropout_rate
FROM cleaned_student_data_corrected;


-- =====================================================
-- SECTION 5: DROPOUT ANALYSIS BY STUDENT FACTORS
-- =====================================================

-- 5.1 Dropout rate by gender
SELECT
    gender,
    COUNT(*) AS total_students,
    SUM(CASE WHEN target = 'Dropout' THEN 1 ELSE 0 END)
        AS total_dropouts,
    ROUND(
        SUM(CASE WHEN target = 'Dropout' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*),
        2
    ) AS dropout_rate
FROM cleaned_student_data_corrected
GROUP BY gender;


-- 5.2 Dropout rate by tuition fee status
SELECT
    tuition_fees_up_to_date,
    COUNT(*) AS total_students,
    SUM(CASE WHEN target = 'Dropout' THEN 1 ELSE 0 END)
        AS total_dropouts,
    ROUND(
        SUM(CASE WHEN target = 'Dropout' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*),
        2
    ) AS dropout_rate
FROM cleaned_student_data_corrected
GROUP BY tuition_fees_up_to_date;


-- 5.3 Dropout rate by scholarship status
SELECT
    scholarship_holder,
    COUNT(*) AS total_students,
    SUM(CASE WHEN target = 'Dropout' THEN 1 ELSE 0 END)
        AS total_dropouts,
    ROUND(
        SUM(CASE WHEN target = 'Dropout' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*),
        2
    ) AS dropout_rate
FROM cleaned_student_data_corrected
GROUP BY scholarship_holder;


-- 5.4 Dropout rate by course
SELECT
    course,
    COUNT(*) AS total_students,
    SUM(CASE WHEN target = 'Dropout' THEN 1 ELSE 0 END)
        AS total_dropouts,
    ROUND(
        SUM(CASE WHEN target = 'Dropout' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*),
        2
    ) AS dropout_rate
FROM cleaned_student_data_corrected
GROUP BY course
ORDER BY dropout_rate DESC;


-- =====================================================
-- END OF DATA ANALYSIS
-- =====================================================
