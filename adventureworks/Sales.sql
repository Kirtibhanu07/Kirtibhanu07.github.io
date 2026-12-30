-- Import Sales.csv as sales_data. Run each query separately.
SELECT COUNT(*) AS order_lines, SUM(units) AS units_sold FROM sales_data;

SELECT channel, SUM(sales) AS revenue, SUM(sales-cost) AS gross_profit,
 ROUND(100.0*SUM(sales-cost)/SUM(sales),2) AS margin_pct
FROM sales_data GROUP BY channel;

SELECT category, SUM(sales-cost) AS gross_profit
FROM sales_data GROUP BY category ORDER BY gross_profit DESC;

SELECT region, SUM(sales) AS revenue FROM sales_data GROUP BY region ORDER BY revenue DESC;

SELECT month, SUM(sales) AS revenue FROM sales_data GROUP BY month ORDER BY month;

SELECT product, SUM(sales-cost) AS gross_profit FROM sales_data
GROUP BY product HAVING SUM(sales-cost)<0 ORDER BY gross_profit;

-- price_gap stores the observed gap, not a verified discount.
SELECT channel, COUNT(*) AS lines_with_gap, SUM(price_gap) AS price_gap
FROM sales_data WHERE CAST(price_gap AS REAL)>0.01 GROUP BY channel;
