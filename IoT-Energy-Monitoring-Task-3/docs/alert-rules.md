# Alert Rules — Task 3: Build Alerts

These are documented project assumptions for the fictional/synthetic practice dataset, not real-world safety limits.

| Rule | Condition on per-sensor trailing rolling average | Alert |
|---|---:|---|
| Normal | Below 300 W | NORMAL |
| Elevated usage | 300 W to below 350 W | WARNING |
| High usage | 350 W or above | HIGH |

## Calculation
- Window size: latest 3 readings for the same `sensor_id`.
- The average is the arithmetic mean of the available readings in that sensor's window.
- The first and second readings for a sensor use the available 1 or 2 readings; from the third reading onward, the window contains the latest 3 readings.
- Each sensor has its own independent window.
- Thresholds apply to `rolling_average_watts`, not to a single raw reading.
- Negative or non-numeric `watts`, and rows missing `timestamp`, `sensor_id`, or `watts`, are rejected with an error.
- Units: watts (W). Original fields are retained in the output.
