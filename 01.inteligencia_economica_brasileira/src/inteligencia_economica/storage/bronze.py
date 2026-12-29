import json
from datetime import UTC, datetime, timezone
from pathlib import Path

def save_bronze (records: list[dict], indicator: str, series_code: int, output_dir: str = "data/bronze") -> Path:
    extraction_time = datetime.now(UTC).strftime("%Y-%m-%d_%H-%M-%S") + ".json"

    folder = (Path(output_dir)/indicator/f"extraction_time={extraction_time}")

    folder.mkdir(parents = True, exist_ok = True)

    filename = (f"{extraction_time}.json")
    filepath = folder / filename

    payload = {
        "metadata": {
            "source": "Banco Central do Brasil",
            "indicator": indicator,
            "extracted_at": extraction_time.isoformat(),
            "pipeline_version": "0.2.0",
            "record count": len(records),
        }, "data": records,
    }

    filepath.write_text(json.dumps(
        payload,
        ensure_ascii= False,
        indent= 2,
    ), encoding= "utf-8")

    return filepath