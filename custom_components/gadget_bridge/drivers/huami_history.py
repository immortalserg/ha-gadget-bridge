"""Minute records compatible with Huami FetchActivityOperation (4/8 bytes)."""
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone


@dataclass(frozen=True)
class ActivityMinute:
    timestamp: datetime
    raw_kind: int
    intensity: int
    steps: int
    heart_rate_raw: int
    extra_raw: tuple[int, int, int, int] | None = None


def decode_minutes(payload: bytes, start: datetime, sample_size: int) -> list[ActivityMinute]:
    if sample_size not in (4, 8) or len(payload) % sample_size:
        raise ValueError("Invalid activity record size")
    if start.utcoffset() is None:
        raise ValueError("Activity timestamp must include timezone")
    start = start.astimezone(timezone.utc)
    result = []
    for offset in range(0, len(payload), sample_size):
        row = payload[offset:offset + sample_size]
        extra = tuple(row[4:8]) if sample_size == 8 else None
        result.append(ActivityMinute(start + timedelta(minutes=offset // sample_size), *row[:4], extra))
    return result
