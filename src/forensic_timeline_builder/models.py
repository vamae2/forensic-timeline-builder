"""Data models for normalized forensic timeline events."""

import re
from dataclasses import dataclass
from datetime import datetime, timedelta


def _validate_timestamp_utc(value: datetime) -> None:
    if not isinstance(value, datetime):
        raise TypeError("timestamp_utc must be a datetime instance.")

    offset = value.utcoffset()
    if offset is None:
        raise ValueError("timestamp_utc must be timezone-aware.")
    if offset != timedelta(0):
        raise ValueError("timestamp_utc must have a UTC offset of zero.")


def _validate_non_blank_string(value: str, field_name: str) -> None:
    if not isinstance(value, str):
        raise TypeError(f"{field_name} must be a string.")
    if not value.strip():
        raise ValueError(f"{field_name} must not be empty or whitespace-only.")


def _validate_sha256(value: str) -> None:
    if not isinstance(value, str):
        raise TypeError("source_sha256 must be a string.")
    if re.fullmatch(r"[0-9A-Fa-f]{64}", value) is None:
        raise ValueError(
            "source_sha256 must contain exactly 64 hexadecimal characters."
        )


@dataclass(frozen=True, slots=True, kw_only=True, order=False, eq=True)
class NormalizedEvent:
    """A normalized event with preserved timestamp and traceable evidence metadata.

    The raw timestamp preserves the source representation alongside its normalized
    UTC value. Source metadata identifies the evidence file and record for
    traceability. Immutability helps prevent accidental changes that could
    compromise timeline reliability.
    """

    timestamp_utc: datetime
    timestamp_raw: str
    event_type: str
    message: str
    source_name: str
    source_type: str
    source_sha256: str
    source_ref: str

    def __post_init__(self) -> None:
        _validate_timestamp_utc(self.timestamp_utc)
        _validate_non_blank_string(self.timestamp_raw, "timestamp_raw")
        _validate_non_blank_string(self.event_type, "event_type")
        _validate_non_blank_string(self.message, "message")
        _validate_non_blank_string(self.source_name, "source_name")
        _validate_non_blank_string(self.source_type, "source_type")
        _validate_sha256(self.source_sha256)
        _validate_non_blank_string(self.source_ref, "source_ref")
