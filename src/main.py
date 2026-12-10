"""Entry point for the Bike Sharing ETL pipeline."""

from __future__ import annotations
from src.utils.config import DAY_CSV

def main() -> int:
    """Run the ETL pipeline entry point and return the process exit code."""
    print("Bike Sharing ETL pipeline!")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
