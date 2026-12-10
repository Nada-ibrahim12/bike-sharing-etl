"""Custom exceptions for the extraction layer.

All extraction errors inherit from ExtractionError so that callers can
catch a single base class without knowing which specific failure occurred.
"""

from __future__ import annotations

class ExtractionError(Exception):
    """Base class for all extraction errors."""


class FileMissingError(ExtractionError):
    """Raised when a required file is not found."""


class FileEmptyError(ExtractionError):
    """Raised when a required file is empty."""


class FileFormatError(ExtractionError):
    """Raised when a required file is not in the expected format."""

    
class FileReadError(ExtractionError):
    """Raised when a required file cannot be read."""

    
class FileWriteError(ExtractionError):
    """Raised when a required file cannot be written."""

    
class DataValidationError(ExtractionError):
    """Raised when the extracted data does not meet validation criteria."""
    
