from unittest.mock import Mock

from app.services import availability_service


def _result(*, row=None, rows=None):
    result = Mock()
    result.mappings.return_value.first.return_value = row
    result.mappings.return_value.all.return_value = rows
    return result


def test_get_seat_availability_allows_back_to_back_use_but_blocks_overlap(
    monkeypatch,
) -> None:
    db = Mock()
    db.execute.side_effect = [
        _result(
            row={
                "train_run_id": 42,
                "train_id": 10,
                "service_date": "2026-01-12",
                "origin_sequence": 2,
                "departure_at": "2026-01-12 08:00:00",
                "origin_name": "Origin",
                "destination_sequence": 4,
                "arrival_at": "2026-01-12 10:00:00",
                "destination_name": "Destination",
            }
        ),
        _result(
            rows=[
                {
                    "seat_id": 101,
                    "seat_number": "S1",
                    "compartment_number": "S1",
                    "compartment_type": "Sleeper",
                },
                {
                    "seat_id": 102,
                    "seat_number": "S2",
                    "compartment_number": "S1",
                    "compartment_type": "Sleeper",
                },
            ]
        ),
        _result(
            rows=[
                {"seat_id": 101, "from_sequence": 1, "to_sequence": 2},
                {"seat_id": 102, "from_sequence": 3, "to_sequence": 5},
            ]
        ),
    ]
    monkeypatch.setattr(
        availability_service,
        "get_booking_fare",
        lambda *args: {"per_passenger_total": 100},
    )

    availability = availability_service.get_seat_availability(
        db,
        train_run_id=42,
        from_station_id=2,
        to_station_id=4,
    )

    assert [seat["is_available"] for seat in availability["seats"]] == [True, False]
    assert [seat["fare_per_passenger"] for seat in availability["seats"]] == [
        100,
        100,
    ]
