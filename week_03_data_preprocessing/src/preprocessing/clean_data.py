from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1]))
from utils.csv_tools import read_csv, write_csv

BASE = Path(__file__).resolve().parents[2]

def clean_data():
    raw = read_csv(BASE / "data" / "raw" / "weather.csv")
    cleaned = []
    for r in raw:
        temp = float(r["temperature_c"])
        hum = max(0.0, min(100.0, float(r["humidity_pct"])))
        press = max(900.0, min(1100.0, float(r["pressure_hpa"])))
        wind = max(0.0, float(r["wind_kmh"]))
        cloud = max(0.0, min(100.0, float(r["cloud_pct"])))
        cond = r["condition"].strip().title()

        cleaned.append({
            "record_id": r["record_id"].strip(),
            "date": r["date"].strip(),
            "temperature_c": f"{temp:.1f}",
            "humidity_pct": f"{hum:.0f}",
            "pressure_hpa": f"{press:.0f}",
            "wind_kmh": f"{wind:.1f}",
            "cloud_pct": f"{cloud:.0f}",
            "condition": cond
        })
    write_csv(BASE / "data" / "processed" / "weather_clean.csv", cleaned)
    print(f"Wrote {len(cleaned)} cleaned records to data/processed/weather_clean.csv")

if __name__ == "__main__":
    clean_data()
