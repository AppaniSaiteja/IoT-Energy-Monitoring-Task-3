"""
Task 3 - Build Alerts
Uses only Python's standard library. Run from the project folder.
"""
import csv
import os
from collections import defaultdict, deque
from statistics import mean

WINDOW_SIZE = 3
WARNING_THRESHOLD_W = 300.0
HIGH_THRESHOLD_W = 350.0

REQUIRED_FIELDS = ["timestamp", "sensor_id", "watts", "voltage", "status"]

def load_readings(input_path):
    """Load and validate records. Raises clear errors for missing/empty/invalid input."""
    if not os.path.exists(input_path):
        raise FileNotFoundError("Input file not found: " + input_path)
    with open(input_path, "r", newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError("Input CSV is empty or has no header.")
        missing = [field for field in REQUIRED_FIELDS if field not in reader.fieldnames]
        if missing:
            raise ValueError("Missing required column(s): " + ", ".join(missing))
        rows = list(reader)
    if not rows:
        raise ValueError("Input CSV contains a header but no data rows.")
    return rows

def calculate_alerts(rows):
    """Calculate a trailing 3-reading average independently for each sensor."""
    history = defaultdict(lambda: deque(maxlen=WINDOW_SIZE))
    results = []
    for row_number, row in enumerate(rows, start=2):
        sensor = (row.get("sensor_id") or "").strip()
        timestamp = (row.get("timestamp") or "").strip()
        watts_text = (row.get("watts") or "").strip()
        if not sensor or not timestamp or not watts_text:
            raise ValueError("Missing sensor_id, timestamp, or watts at CSV row " + str(row_number))
        try:
            watts = float(watts_text)
        except ValueError:
            raise ValueError("Watts must be numeric at CSV row " + str(row_number))
        if watts < 0:
            raise ValueError("Watts cannot be negative at CSV row " + str(row_number))
        history[sensor].append(watts)
        rolling_avg = mean(history[sensor])
        if rolling_avg >= HIGH_THRESHOLD_W:
            level, message = "HIGH", "High energy usage: rolling average is at or above 350 W."
        elif rolling_avg >= WARNING_THRESHOLD_W:
            level, message = "WARNING", "Elevated energy usage: rolling average is at or above 300 W."
        else:
            level, message = "NORMAL", "Usage is below the warning threshold."
        result = dict(row)
        result["rolling_average_watts"] = round(rolling_avg, 2)
        result["readings_in_average"] = len(history[sensor])
        result["alert_level"] = level
        result["alert_message"] = message
        results.append(result)
    return results

def write_csv(rows, output_path):
    if not rows:
        raise ValueError("There are no results to write.")
    fieldnames = list(rows[0].keys())
    with open(output_path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

def run_pipeline(input_path, output_path):
    rows = load_readings(input_path)
    results = calculate_alerts(rows)
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    write_csv(results, output_path)
    return results

if __name__ == "__main__":
    project_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    input_file = os.path.join(project_dir, "data", "practice-data.csv")
    output_file = os.path.join(project_dir, "output", "alert-results.csv")
    results = run_pipeline(input_file, output_file)
    counts = {}
    for item in results:
        counts[item["alert_level"]] = counts.get(item["alert_level"], 0) + 1
    print("TASK 3 ALERT PIPELINE COMPLETED")
    print("Input records:", len(results))
    print("Output file:", output_file)
    print("Alert counts:", counts)
    summary = {
        "project": "IoT Energy Monitoring - Task 3: Build Alerts",
        "input_file": "data/practice-data.csv",
        "input_records": len(results),
        "rolling_window_readings": WINDOW_SIZE,
        "thresholds_watts": {"warning": WARNING_THRESHOLD_W, "high": HIGH_THRESHOLD_W},
        "alert_counts": counts,
        "output_file": "output/alert-results.csv",
        "note": "Thresholds are illustrative project assumptions for synthetic practice data."
    }
    summary_path = os.path.join(project_dir, "output", "alert-summary.json")
    with open(summary_path, "w", encoding="utf-8") as handle:
        import json
        json.dump(summary, handle, indent=2)
    print("Summary file:", summary_path)
