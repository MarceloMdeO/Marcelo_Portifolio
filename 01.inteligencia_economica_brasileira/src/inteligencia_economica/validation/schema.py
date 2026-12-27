from datetime import datetime
from decimal import Decimal, InvalidOperation
from zoneinfo import ZoneInfo


def validate_bcb_records(records: list[dict]) -> dict:
    errors=[]
    seen_dates = set()

    if not records:
        errors.append("Nenhum registro encontrado.")

    for index, record in enumerate(records):
        if not isinstance(record, dict):
            errors.append(f"Registro {index}: formato inválido")
            continue

        if "data" not in record or "valor" not in record:
            errors.append(f"Registro {index}: campos obrigatórios ausentes.")
            continue

        try:
            parsed_date = datetime.strptime(record["data"], "%d/%m/%Y").replace(tzinfo=ZoneInfo("America/Sao_Paulo"))

            if parsed_date in seen_dates:
                errors.append(f"Resgistro {index}: data duplicada.")

            seen_dates.add(parsed_date)
        except (ValueError, TypeError):
            errors.append(f"Regsitro {index}: data inválida.")

        try:
            value = Decimal(str(record["valor"]).replace(",", "."))
            if not value.is_finite():
                raise ValueError("Valor não finito")
        except (InvalidOperation, ValueError, TypeError):
            errors.append(f"Registro {index}: valor inválido")

    return {
        "valid": len(errors) == 0,
        "record_count": len(records),
        "error_count": len(errors),
        "errors": errors,
    }

