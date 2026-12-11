
import pandas as pd
import pytest

from hospital_booking import (
    REQUIRED_COLUMNS,
    load_appointments,
    analyze_appointments,
    benchmark_analysis
)


def sample_data(rows=10):
    return pd.DataFrame({
        "Appointment_ID": range(1, rows + 1),
        "Patient_Name": ["Patient"] * rows,
        "Doctor_Name": ["Dr. Sharma"] * rows,
        "Department": ["Cardiology"] * rows,
        "Appointment_Date": ["2026-12-12"] * rows,
        "Appointment_Time": ["09:00"] * rows,
        "Status": ["Booked"] * rows,
        "Fee": [500] * rows
    })


def test_load_appointments():
    df = load_appointments()
    assert len(df) == 10
    assert list(df.columns) == REQUIRED_COLUMNS


def test_analysis_results():
    df = sample_data()
    result = analyze_appointments(df)

    assert result["total_appointments"] == 10
    assert result["booked_appointments"] == 10
    assert result["total_fees"] == 5000


def test_empty_dataset():
    with pytest.raises(ValueError):
        analyze_appointments(pd.DataFrame())


def test_wrong_type_input():
    with pytest.raises(TypeError):
        analyze_appointments("invalid data")


def test_large_dataset():
    df = sample_data(100000)
    result = analyze_appointments(df)

    assert result["total_appointments"] == 100000


def test_invalid_benchmark_runs():
    df = sample_data()

    with pytest.raises(ValueError):
        benchmark_analysis(df, 0)


def test_duplicate_appointment_ids(tmp_path):
    df = sample_data(3)
    df.loc[2, "Appointment_ID"] = 1

    file_path = tmp_path / "duplicate.csv"
    df.to_csv(file_path, index=False)

    with pytest.raises(ValueError):
        load_appointments(file_path)


def test_missing_columns(tmp_path):
    df = pd.DataFrame({"Appointment_ID": [1]})

    file_path = tmp_path / "missing.csv"
    df.to_csv(file_path, index=False)

    with pytest.raises(ValueError):
        load_appointments(file_path)


def test_negative_fee():
    df = sample_data()
    df.loc[0, "Fee"] = -500

    with pytest.raises(ValueError):
        load_appointments_from_dataframe(df)


def load_appointments_from_dataframe(df):
    # Validate the DataFrame through a temporary CSV file.
    import tempfile
    from pathlib import Path

    with tempfile.TemporaryDirectory() as folder:
        file_path = Path(folder) / "test.csv"
        df.to_csv(file_path, index=False)
        return load_appointments(file_path)
