
CREATE DATABASE IF NOT EXISTS student_retention;
USE student_retention;

CREATE TABLE IF NOT EXISTS raw_student_data_corrected (
    marital_status INT,
    application_mode INT,
    application_order INT,
    course INT,
    daytime_evening_attendance INT,
    previous_qualification INT,
    previous_qualification_grade DECIMAL(5,2),
    nationality INT,
    mother_qualification INT,
    father_qualification INT,
    mother_occupation INT,
    father_occupation INT,
    admission_grade DECIMAL(5,2),
    displaced INT,
    educational_special_needs INT,
    debtor INT,
    tuition_fees_up_to_date INT,
    gender INT,
    scholarship_holder INT,
    age_at_enrollment INT,
    international_student INT,
    curricular_units_1st_sem_credited INT,
    curricular_units_1st_sem_enrolled INT,
    curricular_units_1st_sem_evaluations INT,
    curricular_units_1st_sem_approved INT,
    curricular_units_1st_sem_grade DECIMAL(5,2),
    curricular_units_1st_sem_without_evaluations INT,
    curricular_units_2nd_sem_credited INT,
    curricular_units_2nd_sem_enrolled INT,
    curricular_units_2nd_sem_evaluations INT,
    curricular_units_2nd_sem_approved INT,
    curricular_units_2nd_sem_grade DECIMAL(5,2),
    curricular_units_2nd_sem_without_evaluations INT,
    unemployment_rate DECIMAL(5,2),
    inflation_rate DECIMAL(5,2),
    gdp DECIMAL(7,2),
    target VARCHAR(20)
);

DESCRIBE raw_student_data_corrected;

SELECT COUNT(*) AS total_students
FROM raw_student_data_corrected;

SELECT *
FROM raw_student_data_corrected
LIMIT 5;
