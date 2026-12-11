
import json
import logging
import time
from pathlib import Path

import numpy as np
import pandas as pd
import scipy
import sklearn


BASE_DIR = Path(__file__).parent

# Load external settings
with open(BASE_DIR / "config.json", "r", encoding="utf-8") as file:
    CONFIG = json.load(file)

DATA_FILE = BASE_DIR / CONFIG["data_file"]

logging.basicConfig(
    filename=BASE_DIR / CONFIG["log_file"],
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


REQUIRED_COLUMNS = [
    "Appointment_ID",
    "Patient_Name",
    "Doctor_Name",
    "Department",
    "Appointment_Date",
    "Appointment_Time",
    "Status",
    "Fee"
]


def load_appointments(file_path=DATA_FILE):
    """Load and validate appointment records."""
    try:
        df = pd.read_csv(file_path)

        if df.empty:
            raise ValueError("Appointment dataset is empty.")

        missing = set(REQUIRED_COLUMNS) - set(df.columns)
        if missing:
            raise ValueError(f"Missing columns: {sorted(missing)}")

        if df["Appointment_ID"].isna().any():
            raise ValueError("Appointment IDs cannot be empty.")

        if df["Appointment_ID"].duplicated().any():
            raise ValueError("Duplicate appointment IDs found.")

        df["Appointment_Date"] = pd.to_datetime(
            df["Appointment_Date"], errors="raise"
        )
        df["Fee"] = pd.to_numeric(df["Fee"], errors="raise")

        if (df["Fee"] < 0).any():
            raise ValueError("Appointment fees cannot be negative.")

        return df

    except (OSError, ValueError, TypeError, pd.errors.ParserError) as error:
        logging.exception("Could not load appointments")
        raise ValueError(f"Appointment data error: {error}") from error


def analyze_appointments(df):
    """Generate basic hospital appointment statistics."""
    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if df.empty:
        raise ValueError("Cannot analyze an empty dataset.")

    missing = set(REQUIRED_COLUMNS) - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")

    return {
        "total_appointments": len(df),
        "booked_appointments": int((df["Status"] == "Booked").sum()),
        "completed_appointments": int((df["Status"] == "Completed").sum()),
        "cancelled_appointments": int((df["Status"] == "Cancelled").sum()),
        "total_fees": float(df["Fee"].sum()),
        "average_fee": float(df["Fee"].mean())
    }


def benchmark_analysis(df, runs=5):
    """Measure analysis execution time."""
    if not isinstance(runs, int) or isinstance(runs, bool) or runs < 1:
        raise ValueError("Benchmark runs must be a positive integer.")

    durations = []

    for _ in range(runs):
        start = time.perf_counter()
        analyze_appointments(df)
        durations.append(time.perf_counter() - start)

    return {
        "runs": runs,
        "average_seconds": float(np.mean(durations)),
        "minimum_seconds": float(np.min(durations)),
        "maximum_seconds": float(np.max(durations))
    }


def run_project():
    print("HOSPITAL APPOINTMENT BOOKING")
    print("-" * 40)

    print("\nDATA SCIENCE LIBRARY VERSIONS")
    print("Pandas:", pd.__version__)
    print("NumPy:", np.__version__)
    print("SciPy:", scipy.__version__)
    print("Scikit-learn:", sklearn.__version__)

    df = load_appointments()

    print("\nAPPOINTMENT RECORDS")
    print(df.to_string(index=False))

    print("\nAPPOINTMENT ANALYSIS")
    for key, value in analyze_appointments(df).items():
        print(f"{key.replace('_', ' ').title()}: {value}")

    result = benchmark_analysis(
        df, CONFIG["benchmark_runs"]
    )

    print("\nPERFORMANCE MEASUREMENT")
    print("Number of runs:", result["runs"])
    print(f"Average time: {result['average_seconds']:.8f} seconds")
    print(f"Minimum time: {result['minimum_seconds']:.8f} seconds")
    print(f"Maximum time: {result['maximum_seconds']:.8f} seconds")

    print("\nHospital appointment analysis completed successfully!")


if __name__ == "__main__":
    try:
        run_project()
    except Exception as error:
        logging.exception("Project execution failed")
        print("Error:", error)
