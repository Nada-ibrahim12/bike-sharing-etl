from __future__ import annotations
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2] 
DATA_DIR = PROJECT_ROOT / 'data'
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
LOGS_DIR = PROJECT_ROOT / "logs"
DAY_CSV = RAW_DATA_DIR / "day.csv"
HOUR_CSV = RAW_DATA_DIR / "hour.csv"
if __name__ == "__main__":
    print(f"PROJECT_ROOT      = {PROJECT_ROOT}")
    print(f"DATA_DIR          = {DATA_DIR}")
    print(f"RAW_DATA_DIR      = {RAW_DATA_DIR}")
    print(f"PROCESSED_DATA_DIR= {PROCESSED_DATA_DIR}")
    print(f"LOGS_DIR          = {LOGS_DIR}")
    print(f"DAY_CSV           = {DAY_CSV}")
    print(f"HOUR_CSV          = {HOUR_CSV}")