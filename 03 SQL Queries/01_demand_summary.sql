-- ERCOT Electricity Demand Summary

SELECT
    COUNT(*) AS total_records,
    ROUND(AVG(demand_mwh), 2) AS average_demand,
    MAX(demand_mwh) AS peak_demand,
    MIN(demand_mwh) AS lowest_demand,
    ROUND(SUM(demand_mwh), 2) AS total_demand
FROM energy_demand;