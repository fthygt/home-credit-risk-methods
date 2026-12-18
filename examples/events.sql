-- Entirely invented parcel events. Day zero is the review cutoff.
WITH parcels(code) AS (VALUES ('birch'), ('cedar'), ('elm'), ('pine')),
events(code, event_day, available_day, damaged) AS (
    VALUES ('birch', -5, -4, 1), ('birch', -2, -1, 0),
           ('cedar', -7, -6, 0), ('elm', -3, 1, 1),
           ('pine', 0, 0, 1), ('pine', -8, -7, NULL)
),
summary AS (
    SELECT code, COUNT(*) AS visible_events,
           COUNT(damaged) AS measured, AVG(damaged) AS damage_share
    FROM events
    WHERE event_day < 0 AND available_day < 0
    GROUP BY code
)
SELECT p.code, COALESCE(s.visible_events, 0), COALESCE(s.measured, 0),
       s.damage_share
FROM parcels AS p
LEFT JOIN summary AS s ON s.code = p.code
ORDER BY p.code;
