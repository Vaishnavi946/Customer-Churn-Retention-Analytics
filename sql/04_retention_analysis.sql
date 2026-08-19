-- ============================================================
-- CUSTOMER CHURN & RETENTION ANALYTICS
-- PHASE 5 - SQL BUSINESS ANALYSIS
-- FILE: 04_retention_analysis.sql
-- ============================================================


-- ============================================================
-- 1. MONTHLY REVENUE FROM ALL CUSTOMERS
-- ============================================================

SELECT
    ROUND(SUM(MonthlyCharges), 2) AS total_monthly_revenue
FROM customers;


-- ============================================================
-- 2. MONTHLY REVENUE FROM CHURNED CUSTOMERS
-- ============================================================

SELECT
    ROUND(SUM(MonthlyCharges), 2) AS churned_monthly_revenue
FROM customers
WHERE Churn = 'Yes';


-- ============================================================
-- 3. MONTHLY REVENUE FROM RETAINED CUSTOMERS
-- ============================================================

SELECT
    ROUND(SUM(MonthlyCharges), 2) AS retained_monthly_revenue
FROM customers
WHERE Churn = 'No';


-- ============================================================
-- 4. REVENUE AT RISK BY CONTRACT
-- ============================================================

SELECT
    Contract,

    COUNT(*) AS total_customers,

    SUM(
        CASE
            WHEN Churn = 'Yes' THEN 1
            ELSE 0
        END
    ) AS churned_customers,

    ROUND(
        SUM(
            CASE
                WHEN Churn = 'Yes'
                THEN MonthlyCharges
                ELSE 0
            END
        ),
        2
    ) AS monthly_revenue_at_risk,

    ROUND(
        SUM(MonthlyCharges),
        2
    ) AS total_monthly_revenue

FROM customers

GROUP BY Contract

ORDER BY monthly_revenue_at_risk DESC;


-- ============================================================
-- 5. REVENUE AT RISK BY INTERNET SERVICE
-- ============================================================

SELECT
    InternetService,

    COUNT(*) AS total_customers,

    SUM(
        CASE
            WHEN Churn = 'Yes' THEN 1
            ELSE 0
        END
    ) AS churned_customers,

    ROUND(
        SUM(
            CASE
                WHEN Churn = 'Yes'
                THEN MonthlyCharges
                ELSE 0
            END
        ),
        2
    ) AS monthly_revenue_at_risk

FROM customers

GROUP BY InternetService

ORDER BY monthly_revenue_at_risk DESC;


-- ============================================================
-- 6. REVENUE AT RISK BY PAYMENT METHOD
-- ============================================================

SELECT
    PaymentMethod,

    COUNT(*) AS total_customers,

    SUM(
        CASE
            WHEN Churn = 'Yes' THEN 1
            ELSE 0
        END
    ) AS churned_customers,

    ROUND(
        SUM(
            CASE
                WHEN Churn = 'Yes'
                THEN MonthlyCharges
                ELSE 0
            END
        ),
        2
    ) AS monthly_revenue_at_risk

FROM customers

GROUP BY PaymentMethod

ORDER BY monthly_revenue_at_risk DESC;


-- ============================================================
-- 7. HIGH-RISK NEW CUSTOMERS
-- ============================================================

SELECT
    COUNT(*) AS high_risk_customers,

    SUM(
        CASE
            WHEN Churn = 'Yes' THEN 1
            ELSE 0
        END
    ) AS churned_customers,

    ROUND(
        SUM(MonthlyCharges),
        2
    ) AS total_monthly_revenue,

    ROUND(
        SUM(
            CASE
                WHEN Churn = 'Yes'
                THEN MonthlyCharges
                ELSE 0
            END
        ),
        2
    ) AS monthly_revenue_at_risk

FROM customers

WHERE tenure <= 12
  AND Contract = 'Month-to-month';


-- ============================================================
-- 8. HIGH-RISK FIBER OPTIC CUSTOMERS
-- ============================================================

SELECT
    COUNT(*) AS high_risk_customers,

    SUM(
        CASE
            WHEN Churn = 'Yes' THEN 1
            ELSE 0
        END
    ) AS churned_customers,

    ROUND(
        SUM(MonthlyCharges),
        2
    ) AS total_monthly_revenue,

    ROUND(
        SUM(
            CASE
                WHEN Churn = 'Yes'
                THEN MonthlyCharges
                ELSE 0
            END
        ),
        2
    ) AS monthly_revenue_at_risk

FROM customers

WHERE InternetService = 'Fiber optic'
  AND Contract = 'Month-to-month';


-- ============================================================
-- 9. HIGH-RISK ELECTRONIC CHECK CUSTOMERS
-- ============================================================

SELECT
    COUNT(*) AS high_risk_customers,

    SUM(
        CASE
            WHEN Churn = 'Yes' THEN 1
            ELSE 0
        END
    ) AS churned_customers,

    ROUND(
        SUM(MonthlyCharges),
        2
    ) AS total_monthly_revenue,

    ROUND(
        SUM(
            CASE
                WHEN Churn = 'Yes'
                THEN MonthlyCharges
                ELSE 0
            END
        ),
        2
    ) AS monthly_revenue_at_risk

FROM customers

WHERE PaymentMethod = 'Electronic check'
  AND Contract = 'Month-to-month';


-- ============================================================
-- 10. HIGH-RISK CUSTOMER SEGMENT
-- ============================================================

SELECT

    COUNT(*) AS high_risk_customers,

    SUM(
        CASE
            WHEN Churn = 'Yes' THEN 1
            ELSE 0
        END
    ) AS churned_customers,

    ROUND(
        SUM(MonthlyCharges),
        2
    ) AS total_monthly_revenue,

    ROUND(
        SUM(
            CASE
                WHEN Churn = 'Yes'
                THEN MonthlyCharges
                ELSE 0
            END
        ),
        2
    ) AS monthly_revenue_at_risk,

    ROUND(
        SUM(
            CASE
                WHEN Churn = 'Yes' THEN 1
                ELSE 0
            END
        ) * 100.0 / COUNT(*),
        2
    ) AS churn_rate

FROM customers

WHERE tenure <= 12
  AND Contract = 'Month-to-month'
  AND InternetService = 'Fiber optic'
  AND PaymentMethod = 'Electronic check';


-- ============================================================
-- 11. TOP CUSTOMER SEGMENTS BY REVENUE AT RISK
-- ============================================================

SELECT

    Contract,
    InternetService,
    PaymentMethod,

    COUNT(*) AS total_customers,

    SUM(
        CASE
            WHEN Churn = 'Yes' THEN 1
            ELSE 0
        END
    ) AS churned_customers,

    ROUND(
        SUM(
            CASE
                WHEN Churn = 'Yes'
                THEN MonthlyCharges
                ELSE 0
            END
        ),
        2
    ) AS monthly_revenue_at_risk,

    ROUND(
        SUM(
            CASE
                WHEN Churn = 'Yes' THEN 1
                ELSE 0
            END
        ) * 100.0 / COUNT(*),
        2
    ) AS churn_rate

FROM customers

GROUP BY
    Contract,
    InternetService,
    PaymentMethod

HAVING COUNT(*) >= 20

ORDER BY monthly_revenue_at_risk DESC

LIMIT 10;


-- ============================================================
-- 12. RETENTION OPPORTUNITY
-- ============================================================

SELECT

    Contract,

    COUNT(*) AS customers,

    SUM(
        CASE
            WHEN Churn = 'No' THEN 1
            ELSE 0
        END
    ) AS retained_customers,

    SUM(
        CASE
            WHEN Churn = 'Yes' THEN 1
            ELSE 0
        END
    ) AS churned_customers,

    ROUND(
        AVG(MonthlyCharges),
        2
    ) AS average_monthly_charge

FROM customers

GROUP BY Contract

ORDER BY churned_customers DESC;