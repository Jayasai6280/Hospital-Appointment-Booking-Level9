
# Hospital Appointment Booking - Level 9

## Project Description
This project applies Data Science tooling to a Hospital Appointment Booking system. It loads appointment records, validates data, analyzes booking statistics, and measures execution performance.

## Technologies Used
- Python
- Pandas
- NumPy
- SciPy
- Scikit-learn
- Pytest

## Project Files
- `hospital_booking.py` - Main application
- `appointments.csv` - Sample appointment dataset
- `config.json` - External project settings
- `requirements.txt` - Required libraries
- `test_hospital_booking.py` - Automated tests
- `hospital_errors.log` - Error log

## Features
- Loads and validates appointment records.
- Counts booked, completed and cancelled appointments.
- Calculates total and average appointment fees.
- Handles invalid data and logs errors.
- Measures analysis execution time.
- Tests normal and edge-case inputs.

## Performance Measurement

The analysis was executed 5 times on the local system.

| Measurement | Result |
|---|---:|
| Number of runs | 5 |
| Average execution time | 0.00021336 seconds |
| Minimum execution time | 0.00016160 seconds |
| Maximum execution time | 0.00028440 seconds |

These measurements are specific to the local computer and may vary on other systems.

## Test Results
All 9 automated tests passed.

Test coverage includes:
- Loading appointment records
- Appointment statistics
- Empty dataset
- Wrong-type input
- Large dataset (100,000 records)
- Invalid benchmark runs
- Duplicate appointment IDs
- Missing columns
- Negative appointment fees

## Design Choices
- Pandas is used for tabular data processing.
- NumPy calculates average and minimum/maximum benchmark times.
- `time.perf_counter()` measures execution duration.
- JSON stores settings outside the Python source code.
- Pytest verifies application behavior and edge cases.
- Logging records errors for troubleshooting.

## How to Run

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the application:

```bash
python hospital_booking.py
```

Run tests:

```bash
python -m pytest -v
```

## Conclusion
The Hospital Appointment Booking project successfully demonstrates Data Science environment setup, appointment data validation, statistical analysis, automated testing, error handling and execution-time measurement.
