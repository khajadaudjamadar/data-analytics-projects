-- Create table example for SQLite
CREATE TABLE IF NOT EXISTS patients (
    patient_id TEXT PRIMARY KEY,
    age INTEGER,
    gender TEXT,
    city TEXT,
    diagnosis TEXT,
    doctor_name TEXT,
    admission_date TEXT,
    discharge_date TEXT,
    bill_amount REAL,
    insurance_provider TEXT
);

-- 1. Total patients by diagnosis
SELECT diagnosis, COUNT(*) AS patient_count
FROM patients
GROUP BY diagnosis
ORDER BY patient_count DESC;

-- 2. Average bill amount by diagnosis
SELECT diagnosis, ROUND(AVG(bill_amount), 2) AS avg_bill
FROM patients
GROUP BY diagnosis
ORDER BY avg_bill DESC;

-- 3. Doctor workload
SELECT doctor_name, COUNT(*) AS total_patients
FROM patients
GROUP BY doctor_name
ORDER BY total_patients DESC;

-- 4. Average length of stay in days
SELECT
    diagnosis,
    ROUND(AVG(julianday(discharge_date) - julianday(admission_date)), 2) AS avg_length_of_stay
FROM patients
GROUP BY diagnosis
ORDER BY avg_length_of_stay DESC;

-- 5. Revenue by insurance provider
SELECT insurance_provider, ROUND(SUM(bill_amount), 2) AS total_revenue
FROM patients
GROUP BY insurance_provider
ORDER BY total_revenue DESC;

-- 6. Monthly admissions trend
SELECT strftime('%Y-%m', admission_date) AS month, COUNT(*) AS admissions
FROM patients
GROUP BY month
ORDER BY month;
