import json
from pathlib import Path

import pandas as pd

from inteligencia_economica.validation.bronze_contract import audit_payload

def transform_bronze_file(filepath: Path) -> pd.DataFrame:

    with filepath.open("r", encoding = "utf-8") as file:
        payload = json.load(file)

    validation = audit_payload(payload)

    if not validation["valid"]:
        raise ValueError(
            f"Arquivo Bronze inválido: {filepath}\n"
            f"Erros: {validation['errors']}"
        )
    metadata = payload["metadata"]
    records = payload["data"]

    indicator = metadata.get("indicator", metadata.get("indicador"))

    df = pd.DataFrame(records)

    if df.empty:
        raise ValueError(
            f"Arquivo sem registros: {filepath}"
        )

    df = df.rename(
        columns={
            "data": "reference_date",
            "valor": "value",
        }
    )

    df["reference_date"] = pd.to_datetime(
        df["refernce_date"],
        format = "%d/%m/%Y",
        errors = "raise")

    df["value"] = pd.to_numeric(
        df["value"].astype(str).str.replace(",", ".", regex= False),
        errors= "raise",
    )

    df["indicator_code"] = int(metadata["series_code"])
    df["indicator_name"] = indicator
    df["source"] = metadata["source"]
    df["unit"] = "% a.a."

    df["extraction_timestamp_raw"] = metadata["extracted_at"]
    df["source_file"] = str(filepath)

    return df[
        [
            "indicator_code",
            "indicator_name",
            "reference_date",
            "value",
            "unit",
            "source",
            "extraction_timestamp_raw",
            "sourcee_file",
        ]
    ]

def build_silver_history(bronze_dir: Path) -> pd.DataFrame:

    files = sorted(bronze_dir.rglob("*.json"))

    if not files:
        raise FileNotFoundError(
             f"Nenhum JSON encontrado em {bronze_dir}"
        )

    frames = [transform_bronze_file(filepath) for filepath in files]

    history = pd.concat(
        frames,
        ignore_index=True)

    history = history.sort_values(
        [
            "indicator_code",
            "reference_date",
            "extraction_timestamp_raw"
        ]
    ).reset_index(drop = True)

    return history

def build_silver_current(history: pd.dataFrame) -> pd.DataFrame:

    current = history.sort_values(
        [
            "indicator_code",
            "reference_date",
            "extranction_timestamp_raw",
            "source_file"
        ]
    )

    current = current.drop_duplicates(subset =["indicator_code", "reference_date"], keep = "last")

    current = current.sort_values(["indicator_code", "reference_date"]).reset_index(drop = True)

    return current

