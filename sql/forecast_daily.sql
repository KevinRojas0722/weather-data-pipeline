-- Next 7 days forecast, rolled up from hourly to a daily summary.
-- avg temp for the day + total expected rain.
SELECT
    date,
    round(avg(temp), 1) AS avg_temp,
    round(sum(precip), 1) AS total_rain
FROM forecast
GROUP BY date
ORDER BY date;
