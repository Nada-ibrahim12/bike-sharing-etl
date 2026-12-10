"""CSV extraction functions for the Bike Sharing ETL pipeline.

All functions raise subclasses of ExtractionError so callers can catch
a single base class.
"""

from __future__ import annotations

import logging
from pathlib import Path

import pandas as pd

from src.extraction.exceptions import (
    FileEmptyError,
    FileFormatError,
    FileMissingError,
)

logger = logging.getLogger(__name__)


def extract_csv(file_path: str | Path) -> pd.DataFrame:
    """Load a CSV file into a pandas DataFrame.

    Parameters
    ----------
    file_path : str | Path
        Path to the CSV file to load.

    Returns
    -------
    pd.DataFrame
        The loaded, non-empty DataFrame.

    Raises
    ------
    FileMissingError
        If the file does not exist.
    FileEmptyError
        If the file has 0 bytes or contains no data rows.
    FileFormatError
        If pandas cannot parse the file (corrupt CSV, bad encoding, ...).
    """
    file_path = Path(file_path)

    # Check 1: file exists
    if not file_path.exists():
        logger.warning("Input file missing: %s", file_path)
        raise FileMissingError(f"Input file does not exist: {file_path}")

    # Check 2: file is non-zero bytes (fast fail — no parsing)
    if file_path.stat().st_size == 0:
        logger.warning("Input file is empty (0 bytes): %s", file_path)
        raise FileEmptyError(f"Input file is empty (0 bytes): {file_path}")

    # Check 3: read with pandas
    try:
        df = pd.read_csv(file_path)
    except pd.errors.EmptyDataError as exc:
        logger.warning("CSV is empty (no columns/header): %s", file_path)
        raise FileEmptyError(f"CSV is empty: {file_path}") from exc
    except (pd.errors.ParserError, UnicodeDecodeError) as exc:
        logger.warning("Could not parse CSV %s: %s", file_path, exc)
        raise FileFormatError(f"Could not parse CSV {file_path}: {exc}") from exc

    # Check 4: header-only CSV → empty DataFrame, no exception
    if df.empty:
        logger.warning("CSV parsed but contains 0 data rows: %s", file_path)
        raise FileEmptyError(f"CSV parsed but contains 0 data rows: {file_path}")

    logger.info(
        "Loaded %d rows × %d cols from %s",
        df.shape[0],
        df.shape[1],
        file_path,
    )
    return df