-- Run against the in-memory SQLite database created by validate.py
WITH annual AS (
 SELECT symbol,year,cfo_margin,net_margin,fcf_margin,
 CASE WHEN LEAD(year) OVER (PARTITION BY symbol ORDER BY year)=year+1 THEN LEAD(cfo_margin*sales_index) OVER (PARTITION BY symbol ORDER BY year)/sales_index END AS target
 FROM panel
)
SELECT year,COUNT(*) AS firms,COUNT(target) AS forecasts,
 SUM(CASE WHEN cfo_margin < 0 THEN 1 ELSE 0 END) AS cfo_negative,
 SUM(CASE WHEN fcf_margin < 0 THEN 1 ELSE 0 END) AS fcf_negative,
 AVG(ABS(target-cfo_margin)) AS mae_cash,
 AVG(ABS(target-net_margin)) AS mae_profit
FROM annual GROUP BY year ORDER BY year
