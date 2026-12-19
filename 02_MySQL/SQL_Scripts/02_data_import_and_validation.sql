
USE student_retention;

-- Display the total number of student records imported
SELECT COUNT(*) AS total_students
FROM raw_student_data_corrected;

-- Display the number of students in each target category
SELECT
    target,
    COUNT(*) AS number_of_students
FROM raw_student_data_corrected
GROUP BY target;

-- Validate qualification columns
SELECT
    MIN(previous_qualification) AS min_qualification,
    MAX(previous_qualification) AS max_qualification,
    MIN(previous_qualification_grade) AS min_grade,
    MAX(previous_qualification_grade) AS max_grade
FROM raw_student_data_corrected;

-- Calculate the overall student dropout percentage
SELECT
    ROUND(
        SUM(CASE WHEN target = 'Dropout' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS dropout_percentage
FROM raw_student_data_corrected;

-- Display the distribution of students by gender
SELECT
    gender,
    COUNT(*) AS students
FROM raw_student_data_corrected
GROUP BY gender;

-- Display the number of students with and without scholarships
SELECT
    scholarship_holder,
    COUNT(*) AS students
FROM raw_student_data_corrected
GROUP BY scholarship_holder;

-- Compare scholarship status with student outcomes
SELECT
    scholarship_holder,
    target,
    COUNT(*) AS total_students
FROM raw_student_data_corrected
GROUP BY scholarship_holder, target
ORDER BY scholarship_holder, target;

-- Compare tuition fee status with student outcomes
SELECT
    tuition_fees_up_to_date,
    target,
    COUNT(*) AS total_students
FROM raw_student_data_corrected
GROUP BY tuition_fees_up_to_date, target
ORDER BY tuition_fees_up_to_date, target;

-- Analyze age statistics for each student outcome
SELECT
    target,
    ROUND(AVG(age_at_enrollment), 2) AS average_age,
    MIN(age_at_enrollment) AS minimum_age,
    MAX(age_at_enrollment) AS maximum_age
FROM raw_student_data_corrected
GROUP BY target;

-- Compare average semester grades for each student outcome
SELECT
    target,
    ROUND(AVG(curricular_units_1st_sem_grade), 2) AS avg_first_sem_grade,
    ROUND(AVG(curricular_units_2nd_sem_grade), 2) AS avg_second_sem_grade
FROM raw_student_data_corrected
GROUP BY target;
