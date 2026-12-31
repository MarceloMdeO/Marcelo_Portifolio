import pandas as pd

from inteligencia_economica.transformation.silver import build_silver_current


def test_silver_current_removes_duplicates():

    history = pd.DataFrame({
        "indicator_code": [432, 432],
        "reference_date": pd.to_datetime(["2025-01-02", "2025-01-02"]),
        "value": [12.25, 12.50],
        "extraction_timestamp_raw": ["2026-12-27_18-04-38", "2026-12-27_21-32-22"],
        "source_file": ["first.json", "second.json"]})

    current = build_silver_current(history)

    assert len(current) == 1
    assert current.iloc[0]["value"] == 12.50

    def test_silver_current_preserves_unique_dates():

        history = pd.DataFrame({
            "indicator_code": [432, 432],
            "reference_date": pd.to_datetime(["2025-01-02", "2025-01-03"]),
            "value": [12.25, 12.50],
            "extraction_timestamp_raw": ["2026-12-27_18-04-38", "2026-12-27_18-04-38"],
            "source_file": ["fistr.json, first.json"]})

        current = build_silver_current(history)

        assert len(current) == 2
        assert current["reference_date"].is_unique


