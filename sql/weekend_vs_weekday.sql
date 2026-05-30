-- Weekend vs weekday comparison.
-- dayofweek() in duckdb: Sunday = 0 ... Saturday = 6, so weekend is (0, 6).
-- I roll up to daily first (avg temp + total rain per day) so that "avg rain" comes
-- out as a real daily number instead of a tiny hourly average.
WITH daily AS (
    SELECT
        date,
        CASE WHEN dayofweek(time) IN (0, 6) THEN 'weekend' ELSE 'weekday' END AS day_type,
        avg(temp) AS avg_temp,
        sum(precip) AS rain
    FROM history
    GROUP BY date, day_type
)
SELECT
    day_type,
    round(avg(avg_temp), 1) AS avg_temp,
    round(avg(rain), 1) AS avg_daily_rain
FROM daily
GROUP BY day_type
ORDER BY day_type;
