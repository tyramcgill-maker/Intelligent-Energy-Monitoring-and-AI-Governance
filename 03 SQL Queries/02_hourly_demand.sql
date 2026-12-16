-- Analyze hourly electricity demand patterns

SELECT
    strftime('%H', timestamp) AS hour_of_day,
    COUNT(*) AS observations,
    ROUND(AVG(demand_mwh), 2) AS average_demand,
    MAX(demand_mwh) AS peak_demand,
    MIN(demand_mwh) AS lowest_demand
FROM energy_demand
GROUP BY hour_of_day
ORDER BY hour_of_day;