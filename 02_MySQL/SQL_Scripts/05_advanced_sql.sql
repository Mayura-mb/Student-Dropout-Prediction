
USE student_retention;

-- =====================================================
-- 05: ADVANCED SQL ANALYSIS
-- Project: Student Dropout Prediction & Retention Analytics
-- =====================================================


-- =====================================================
-- 1. DISPLAY SCHOLARSHIP STATUS USING CASE WHEN
-- =====================================================

SELECT
    scholarship_holder,
    CASE
        WHEN scholarship_holder = 1 THEN 'Scholarship'
        ELSE 'No Scholarship'
    END AS scholarship_status,
    COUNT(*) AS total_students
FROM cleaned_student_data_corrected
GROUP BY scholarship_holder;


-- =====================================================
-- 2. DISPLAY STUDENT OUTCOME SUMMARY
-- =====================================================

SELECT
    target,
    COUNT(*) AS total_students,
    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*)
         FROM cleaned_student_data_corrected),
        2
    ) AS percentage
FROM cleaned_student_data_corrected
GROUP BY target;


-- =====================================================
-- 3. IDENTIFY COURSES WITH ABOVE-AVERAGE DROPOUT RATES
-- =====================================================

WITH course_dropout AS (
    SELECT
        course,
        COUNT(*) AS total_students,
        SUM(
            CASE WHEN target = 'Dropout'
            THEN 1 ELSE 0 END
        ) AS dropout_students,
        SUM(
            CASE WHEN target = 'Dropout'
            THEN 1 ELSE 0 END
        ) * 100.0 / COUNT(*) AS dropout_rate
    FROM cleaned_student_data_corrected
    GROUP BY course
)
SELECT
    course,
    total_students,
    dropout_students,
    ROUND(dropout_rate, 2) AS dropout_rate
FROM course_dropout
WHERE dropout_rate > (
    SELECT AVG(dropout_rate)
    FROM course_dropout
)
ORDER BY dropout_rate DESC, course;


-- =====================================================
-- 4. RANK COURSES BASED ON DROPOUT RATE
-- =====================================================

WITH course_dropout AS (
    SELECT
        course,
        COUNT(*) AS total_students,
        SUM(
            CASE WHEN target = 'Dropout'
            THEN 1 ELSE 0 END
        ) AS dropout_students,
        SUM(
            CASE WHEN target = 'Dropout'
            THEN 1 ELSE 0 END
        ) * 100.0 / COUNT(*) AS dropout_rate
    FROM cleaned_student_data_corrected
    GROUP BY course
)
SELECT
    course,
    total_students,
    dropout_students,
    ROUND(dropout_rate, 2) AS dropout_rate,
    RANK() OVER (
        ORDER BY dropout_rate DESC
    ) AS course_rank
FROM course_dropout
ORDER BY course_rank, course;


