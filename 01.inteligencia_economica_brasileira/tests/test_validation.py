
import inteligencia_economica.validation.schema


def test_valid_reocrds ():
    records = [
        {"data": "01/01/2025", "valor": "12.25"},
        {"data": "02/01/2025", "valor": "12.25"}
    ]

    result = inteligencia_economica.validation.schema.validate_bcb_records(records)

    assert result["valid"] is True
    assert result["record_count"] == 2
    assert result["error_count"] == 0

def test_duplicate_dates():
    records = [
        {"data": "01/01/2025", "valor": "12.25"},
        {"data": "01/01/2025", "valor": "12.25"}
    ]

    result = inteligencia_economica.validation.schema.validate_bcb_records(records)

    assert result["valid"] is False
    assert result["error_count"] > 0

def test_invalid_value():

    records = [
        {"data": "01/01/2025", "valor": "abc"},
    ]

    result = inteligencia_economica.validation.schema.validate_bcb_records(records)

    assert result["valid"] is False

def test_empty_response():

    result = inteligencia_economica.validation.schema.validate_bcb_records([])

    assert result["valid"] is False