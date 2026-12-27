import logging
from datetime import date, timedelta

import httpx

logger = logging.getLogger(__name__)

BASE_URL = "https://api.bcb.gov.br/dados/serie"

def fetch_bcb_series(series_code: int, start_date: date, end_date: date, max_retries: int = 3) -> list[dict]:
    if series_code <= 0:
        raise ValueError("Erro série invalida.")

    if start_date > end_date:
        raise ValueError("Data inicial maior que data final.")

    if max_retries < 1:
        raise ValueError("Tentativas se ver um valor válido.")

    url = f"{BASE_URL}/bcdata.sgs.{series_code}/dados"

    all_records = []
    current_start = start_date

    with httpx.Client(timeout=30.0) as client:
        while current_start <= end_date:
            current_end = min(
                current_start + timedelta(days = 365 * 5),
                end_date
            )

            params = {
                "formato": "json",
                "dataInicial": current_start.strftime("%d/%m/%Y"),
                "dataFinal": current_end.strftime("%d/%m/%Y"),
            }

            for attempt in range(max_retries):
                try:
                    response = client.get(url, params=params)
                    response.raise_for_status()

                    records = response.json()

                    if not isinstance(records, list):
                        raise TypeError(f"Erro na resposta da API: esperando 'list', mas recebeu '{type(records).__name__}'.")

                    all_records.extend(records)

                    logger.info("Coletados %s, resistros entre %s e %s",
                                len(records),
                                current_start,
                                current_end,
                    )
                    break

                except (
                    httpx.TimeoutException,
                    httpx.TransportError,
                    httpx.HTTPStatusError,
                ) as error:

                    retryable = not isinstance (
                        error, httpx.HTTPStatusError
                    ) or error.response.status_code in (429, 500, 502, 503, 504)

                    if not retryable or attempt == max_retries - 1:
                        raise
                    wait_seconds = 2 ** attempt

                    logger.warning("Falha na consulta: %s. Nova tentativa em %ss.", error, wait_seconds,)

            current_start = current_end + timedelta(days = 1)

    return all_records
