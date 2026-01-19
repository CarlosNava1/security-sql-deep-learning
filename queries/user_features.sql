SELECT
    u.user_id,
    strftime('%Y-%m-%d %H:00:00', a.event_time) AS time_window,

    COUNT(*) AS total_events,

    SUM(CASE WHEN a.success = 0 THEN 1 ELSE 0 END) AS failed_logins,
    SUM(CASE WHEN a.success = 1 THEN 1 ELSE 0 END) AS success_logins,

    COUNT(DISTINCT a.device_id) AS distinct_devices,

    CAST(SUM(CASE WHEN a.success = 0 THEN 1 ELSE 0 END) AS FLOAT)
    / COUNT(*) AS failure_ratio

FROM auth_logs a
JOIN users u ON a.user_id = u.user_id
GROUP BY u.user_id, time_window;
