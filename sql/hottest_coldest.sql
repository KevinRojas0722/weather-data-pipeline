-- Hottest and coldest day in the 2-year period.
-- First collapse the hourly rows into one avg temp per day (the CTE), then grab the
-- single top and bottom day. UNION ALL stitches both into one result with a label
-- so I don't run two separate queries.
WITH daily AS (
    SELECT date, avg(temp) AS avg_temp
    FROM history
    GROUP BY date
)
(SELECT 'hottest' AS kind, date, round(avg_temp, 1) AS avg_temp
 FROM daily ORDER BY avg_temp DESC LIMIT 1)
UNION ALL
(SELECT 'coldest' AS kind, date, round(avg_temp, 1) AS avg_temp
 FROM daily ORDER BY avg_temp ASC LIMIT 1);
