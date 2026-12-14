from pathlib import Path
from utils.csv_tools import read_csv

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "raw" / "weather.csv"

def main():
    rows = read_csv(DATA_PATH)
    print(f"Loaded {len(rows)} weather observation records.")
    temps = [float(r["temperature_c"]) for r in rows]
    print(f"Average Ambient Temperature: {sum(temps)/len(temps):.1f} °C")
    conditions = {r["condition"] for r in rows}
    print(f"Recorded Weather States    : {', '.join(sorted(conditions))}")

if __name__ == '__main__':
    main()
