from datetime import date, datetime, time, timedelta

import pytest

from app.services.train_run_service import combine_service_time


@pytest.mark.parametrize(
    ("day_offset", "time_value", "expected"),
    [
        (0, time(8, 30), datetime(2026, 1, 12, 8, 30)),
        (1, time(0, 15), datetime(2026, 1, 13, 0, 15)),
        (2, timedelta(hours=25, minutes=10), datetime(2026, 1, 15, 1, 10)),
    ],
)
def test_combine_service_time_applies_day_offset(
    day_offset: int,
    time_value: time | timedelta,
    expected: datetime,
) -> None:
    result = combine_service_time(date(2026, 1, 12), day_offset, time_value)

    assert result == expected


def test_combine_service_time_handles_midnight_rollover() -> None:
    result = combine_service_time(
        date(2026, 1, 12),
        0,
        timedelta(hours=24, minutes=5),
    )

    assert result == datetime(2026, 1, 13, 0, 5)
