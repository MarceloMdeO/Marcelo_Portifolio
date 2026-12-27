import json
import logging
from datetime import date
from pathlib import Path

import yaml

from inteligencia_economica.ingestion.bcb import fetch_bcb_series
from inteligencia_economica.storage.bronze import save_bronze
from inteligencia_economica.validation.schema import validate_bcb_records

logging.basicConfig(level = logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")
logger = logging.getLogger(__name__)

def main():
    config_path = Path("configs/indicators.yaml")

    with config_path.open("r", encoding= "utf-8") as file:
        config = yaml.safe_load(file)

    indicator = config["indicators"]["selic"]

    logger.info("Iniciando ingestão da Selic")

    records = fetch_bcb_series(
        series_code = indicator["series_code"],
        start_date= date.fromisoformat(indicator["start_date"]),
        end_date= date.fromisoformat(indicator["end_date"]),
    )

    validation = validate_bcb_records(records)
    filepath = save_bronze(
        records=records,
        indicator="selic",
        series_code=indicator["series_code"],
        )

    logger.info("Dados armazenados em: %s", filepath)
    logger.info("Resultado da validação: %s", json.dumps(validation,
                                                         ensure_ascii= False),
    )

    if not validation["valid"]:
        raise ValueError("Falha na validação dos dados.")
    logger.info("Pipeline concluído com sucesso.")

if __name__ == "__main__":
    main()
