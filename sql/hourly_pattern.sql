-- Average temperature for each hour of the day, across the whole 2 years.
-- This draws the daily curve: coldest around dawn, warmest in the early afternoon.
SELECT
    hour,
    round(avg(temp), 1) AS avg_temp
FROM history
GROUP BY hour
ORDER BY hour;
