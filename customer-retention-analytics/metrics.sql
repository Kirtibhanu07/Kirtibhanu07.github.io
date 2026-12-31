SELECT buyer,invoice,min(day) AS day,sum(qty*price) AS sales
FROM lines WHERE buyer IS NOT NULL AND qty>0 AND price>0 AND invoice NOT LIKE 'C%'
AND day < '2011-12-01'
GROUP BY buyer,invoice ORDER BY day,invoice
