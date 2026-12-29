-- Import the original Kaggle CSV as employees. Run one statement at a time.
-- 1. How many employee records are there?
SELECT COUNT(*) AS records FROM employees;

-- 2. How many employees left?
SELECT COUNT(*) AS exits FROM employees WHERE Attrition = 'Yes';

-- 3. What is the average monthly income?
SELECT AVG(MonthlyIncome) AS mean_income FROM employees;

-- 4. Compare exits by department.
SELECT Department, COUNT(*) AS exits
FROM employees WHERE Attrition = 'Yes'
GROUP BY Department;

-- 5. Compare overtime groups. Each Yes contributes 1 and each No contributes 0.
-- Averaging those flags gives the share of employees who left.
SELECT OverTime, COUNT(*) AS records,
       100 * AVG(CASE WHEN Attrition = 'Yes' THEN 1.0 ELSE 0 END) AS exit_pct
FROM employees GROUP BY OverTime;

-- 6. Compare satisfaction levels from 1 (low) to 4 (very high).
SELECT JobSatisfaction, COUNT(*) AS records,
       100 * AVG(CASE WHEN Attrition = 'Yes' THEN 1.0 ELSE 0 END) AS exit_pct
FROM employees GROUP BY JobSatisfaction ORDER BY JobSatisfaction;

-- 7. Which roles have the highest exit shares?
SELECT JobRole, COUNT(*) AS records,
       100 * AVG(CASE WHEN Attrition = 'Yes' THEN 1.0 ELSE 0 END) AS exit_pct
FROM employees GROUP BY JobRole ORDER BY exit_pct DESC;

-- 8. Match the pay bands on the dashboard.
SELECT CASE WHEN MonthlyIncome < 3000 THEN 'Under 3000'
            WHEN MonthlyIncome < 6000 THEN '3000-5999'
            WHEN MonthlyIncome < 10000 THEN '6000-9999'
            ELSE '10000+' END AS pay_band,
       COUNT(*) AS records,
       100 * AVG(CASE WHEN Attrition = 'Yes' THEN 1.0 ELSE 0 END) AS exit_pct
FROM employees GROUP BY pay_band;
