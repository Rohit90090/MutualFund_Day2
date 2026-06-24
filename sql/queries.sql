-- 1 Top 5 Funds by AUM
SELECT * FROM fact_aum
ORDER BY aum_crore DESC
LIMIT 5;

-- 2 Average NAV
SELECT AVG(nav) AS avg_nav
FROM fact_nav;

-- 3 Total Transactions
SELECT COUNT(*) AS total_transactions
FROM fact_transactions;

-- 4 SIP Transactions
SELECT COUNT(*) AS sip_count
FROM fact_transactions
WHERE transaction_type='SIP';

-- 5 Redemption Transactions
SELECT COUNT(*) AS redemption_count
FROM fact_transactions
WHERE transaction_type='Redemption';

-- 6 Lumpsum Transactions
SELECT COUNT(*) AS lumpsum_count
FROM fact_transactions
WHERE transaction_type='Lumpsum';

-- 7 Average Expense Ratio
SELECT AVG(expense_ratio_pct)
FROM fact_performance;

-- 8 Maximum Return
SELECT MAX(return_1yr_pct)
FROM fact_performance;

-- 9 Minimum Return
SELECT MIN(return_1yr_pct)
FROM fact_performance;

-- 10 Total NAV Records
SELECT COUNT(*)
FROM fact_nav;