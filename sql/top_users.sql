SELECT
DATE_TRUNC('month',trip_date),
SUM(fare)
FROM fact_trips
GROUP BY 1;