-- ============================================================
-- 1. TOTAL CUSTOMERS
-- ============================================================

SELECT
    COUNT(*) AS total_customers
FROM customers;


-- ============================================================
-- 2. CUSTOMER DISTRIBUTION BY GENDER
-- ============================================================

SELECT
    gender,
    COUNT(*) AS customer_count
FROM customers
GROUP BY gender
ORDER BY customer_count DESC;


-- ============================================================
-- 3. SENIOR CITIZEN DISTRIBUTION
-- ============================================================

SELECT
    SeniorCitizen,
    COUNT(*) AS customer_count
FROM customers
GROUP BY SeniorCitizen
ORDER BY SeniorCitizen;


-- ============================================================
-- 4. PARTNER STATUS
-- ============================================================

SELECT
    Partner,
    COUNT(*) AS customer_count
FROM customers
GROUP BY Partner
ORDER BY customer_count DESC;


-- ============================================================
-- 5. DEPENDENT STATUS
-- ============================================================

SELECT
    Dependents,
    COUNT(*) AS customer_count
FROM customers
GROUP BY Dependents
ORDER BY customer_count DESC;


-- ============================================================
-- 6. TENURE SUMMARY
-- ============================================================

SELECT
    MIN(tenure) AS minimum_tenure_months,
    MAX(tenure) AS maximum_tenure_months,
    ROUND(AVG(tenure), 2) AS average_tenure_months
FROM customers;


-- ============================================================
-- 7. MONTHLY CHARGES SUMMARY
-- ============================================================

SELECT
    ROUND(MIN(MonthlyCharges), 2) AS minimum_monthly_charge,
    ROUND(MAX(MonthlyCharges), 2) AS maximum_monthly_charge,
    ROUND(AVG(MonthlyCharges), 2) AS average_monthly_charge
FROM customers;


-- ============================================================
-- 8. TOTAL CHARGES SUMMARY
-- ============================================================

SELECT
    ROUND(MIN(TotalCharges), 2) AS minimum_total_charges,
    ROUND(MAX(TotalCharges), 2) AS maximum_total_charges,
    ROUND(AVG(TotalCharges), 2) AS average_total_charges
FROM customers;


-- ============================================================
-- 9. CONTRACT DISTRIBUTION
-- ============================================================

SELECT
    Contract,
    COUNT(*) AS customer_count
FROM customers
GROUP BY Contract
ORDER BY customer_count DESC;


-- ============================================================
-- 10. INTERNET SERVICE DISTRIBUTION
-- ============================================================

SELECT
    InternetService,
    COUNT(*) AS customer_count
FROM customers
GROUP BY InternetService
ORDER BY customer_count DESC;


-- ============================================================
-- 11. PAYMENT METHOD DISTRIBUTION
-- ============================================================

SELECT
    PaymentMethod,
    COUNT(*) AS customer_count
FROM customers
GROUP BY PaymentMethod
ORDER BY customer_count DESC;