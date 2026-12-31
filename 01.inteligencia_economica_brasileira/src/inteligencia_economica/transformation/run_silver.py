from pathlib import Path

import pandas as pd

from inteligencia_economica.transformation.silver import build_silver_current, build_silver_history


def main():
    bronze_dir = Path("data/bronze/selic")
    silver_dir = Path("data/silver/selic")

    silver_dir.mkdir(parents= True, exist_ok= True)

    history = build_silver_history(bronze_dir)
    current = build_silver_current(history)

    history_path = silver_dir / "selic_history.parquet"
    current_path = silver_dir / "selic_current.parquet"

    history.to_parquet(history_path, engine="pyarrow", index=False)
    current.to_parquet(current_path, engine="pyarrow", index=False)

    save_current = pd.read_parquet(current_path)

    pd.testing.assert_frame_equal(current, save_current)

    print("Transformação concluída!")
    print(f"Registros históricos: {len(history)}")
    print(f"Registros atuais: {len(current)}")
    print(f"Arquivo Silver: {current_path}")

if __name__ == "__main__":
    main()