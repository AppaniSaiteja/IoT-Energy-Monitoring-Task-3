# IoT Energy Monitoring — Task 3: Build Alerts

## 1. Project purpose
This is a fictional/synthetic IoT energy-monitoring practice project. It calculates a trailing rolling average of power usage (`watts`) separately for each sensor and labels each reading NORMAL, WARNING, or HIGH.

## 2. Files and folders
- `data/practice-data.csv` — original supplied practice input (160 rows, 5 fields).
- `data/data-dictionary.csv` — supplied field definitions and units.
- `data/validation-template-original.csv` — untouched copy of the supplied validation template.
- `data/mock-input.json` — supplied mock input sample.
- `src/alert_engine.py` — Python program that calculates rolling averages and alerts.
- `output/alert-results.csv` — generated output after running the program.
- `output/alert-summary.json` — generated alert count summary.
- `output/validation-results.csv` — completed validation record.
- `tests/test_alert_engine.py` — three validation tests.
- `docs/alert-rules.md` — documented thresholds and calculation assumptions.
- `evidence/` — place screenshots of your actual IDLE test and run results here.

## 3. Tools
- Python 3 (standard library only; no extra packages required).
- Python IDLE for opening and running `.py` files.
- File Explorer and GitHub for organizing and submitting the project.

## 4. Alert rules and assumptions
See `docs/alert-rules.md`. The project uses a per-sensor trailing window of up to 3 readings. WARNING begins at a rolling average of 300 W; HIGH begins at 350 W. These are practice thresholds chosen for this assignment and are not industry or equipment safety limits.

## 5. Beginner setup and run steps (Python IDLE)
1. Download and extract the project ZIP to a folder you can find, such as Desktop.
2. Open Python IDLE.
3. In IDLE choose **File → Open** and open `src/alert_engine.py` from the extracted project folder.
4. Choose **Run → Run Module** (or press **F5**).
5. The Shell should display `TASK 3 ALERT PIPELINE COMPLETED`, the number of input records, the output path, and alert counts.
6. Open the project's `output` folder. Confirm that `alert-results.csv` exists and opens in Excel or a spreadsheet viewer. It contains the original fields plus `rolling_average_watts`, `readings_in_average`, `alert_level`, and `alert_message`.
7. To run tests, in IDLE choose **File → Open**, open `tests/test_alert_engine.py`, then choose **Run → Run Module** (F5). The Shell should show three tests and `OK`.

## 6. Validation cases
- T01 Normal input: a three-reading sensor sample (320, 360, 400 W) gives a rolling average of 360 W and HIGH.
- T02 Missing input: trying to load a nonexistent input CSV raises a clear `FileNotFoundError`.
- T03 Constraint violation: negative watts are rejected with a clear `ValueError`.
Run `tests/test_alert_engine.py` yourself and capture a screenshot of the actual IDLE output. Do not claim a test passed unless you see the result.

## 7. Reproducibility
Keep the original input in `data/`. The program reads that file and writes a separate output in `output/`; it does not overwrite the original input. Run from IDLE as described above.

## 8. Limitations
- This is a local simulation, not a live sensor connection or production alerting service.
- Thresholds are illustrative assignment assumptions, not validated engineering limits.
- The rolling average uses the order of rows in the input; the supplied file is already in timestamp order. If using another dataset, sort it by timestamp first.
- Voltage and status are retained as input fields but are not used to determine alert level in this version.
- No email, SMS, cloud, or dashboard notifications are sent.

## 9. Safety and privacy
Use synthetic or licensed data only. Do not add passwords, API keys, personal information, or confidential records. Do not connect to real accounts or production systems.
