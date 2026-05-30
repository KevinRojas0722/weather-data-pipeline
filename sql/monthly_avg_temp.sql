-- Average temperature per month.
-- date_trunc keeps the year, so Jan 2024 and Jan 2025 stay as separate rows.
-- If I grouped by month(time) instead they'd get merged into one "January".
SELECT
    date_trunc('month', time) AS month,
    round(avg(temp), 1) AS avg_temp
FROM history
GROUP BY month
ORDER BY month;
