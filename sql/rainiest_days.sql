-- Top 10 rainiest days.
-- precip is hourly (mm), so I sum the 24 hours of each day to get the daily total
-- before ranking.
SELECT
    date,
    round(sum(precip), 1) AS total_rain
FROM history
GROUP BY date
ORDER BY total_rain DESC
LIMIT 10;
