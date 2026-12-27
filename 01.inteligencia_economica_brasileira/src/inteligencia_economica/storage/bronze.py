import json
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

def save_bronze (records: list[dict], indicator: str, series_code: int, output_dir: str = "data/bronze") -> Path:
    extraction_time = datetime.now(timezone.utc).strftime("%Y-%m-%d_%H-%M-%S")

    folder = (Path(output_dir)/indicator/f"extraction_time={extraction_time}")

    folder.mkdir(parents = True, exist_ok = True)

    filename = (f"{extraction_time}")
    filepath = folder / filename

    payload = {
        "metadata": {
            "source": "Banco Central do Brasil",
            "series_code": series_code,
            "indicador": indicator,
            "extracted_at": extraction_time,
            "pipeline_version": "0.1.0",
            "record count": len(records),
        }, "data": records,
    }

    filepath.write_text(json.dumps(
        payload,
        ensure_ascii= False,
        indent= 2,
    ), encoding= "utf-8")

    return filepath