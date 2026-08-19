-- ============================================================
-- 1. TOTAL NUMBER OF CUSTOMERS
-- ============================================================

SELECT COUNT(*) AS total_customers
FROM customers;


-- ============================================================
-- 2. CHECK FOR DUPLICATE CUSTOMER IDs
-- ============================================================

SELECT
    customerID,
    COUNT(*) AS customer_count
FROM customers
GROUP BY customerID
HAVING COUNT(*) > 1;


-- ============================================================
-- 3. CHECK CHURN VALUES
-- ============================================================

SELECT
    Churn,
    COUNT(*) AS customer_count
FROM customers
GROUP BY Churn;


-- ============================================================
-- 4. CHECK CONTRACT VALUES
-- ============================================================

SELECT
    Contract,
    COUNT(*) AS customer_count
FROM customers
GROUP BY Contract;


-- ============================================================
-- 5. CHECK INTERNET SERVICE VALUES
-- ============================================================

SELECT
    InternetService,
    COUNT(*) AS customer_count
FROM customers
GROUP BY InternetService;


-- ============================================================
-- 6. CHECK PAYMENT METHOD VALUES
-- ============================================================

SELECT
    PaymentMethod,
    COUNT(*) AS customer_count
FROM customers
GROUP BY PaymentMethod;


-- ============================================================
-- 7. CHECK FOR NULL VALUES IN IMPORTANT NUMERIC COLUMNS
-- ============================================================

SELECT
    COUNT(*) AS total_rows,
    SUM(
        CASE
            WHEN tenure IS NULL THEN 1
            ELSE 0
        END
    ) AS null_tenure,
    SUM(
        CASE
            WHEN MonthlyCharges IS NULL THEN 1
            ELSE 0
        END
    ) AS null_monthly_charges,
    SUM(
        CASE
            WHEN TotalCharges IS NULL THEN 1
            ELSE 0
        END
    ) AS null_total_charges
FROM customers;