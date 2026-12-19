"""Data models for normalized forensic timeline events."""

from dataclasses import dataclass
from datetime import datetime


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
