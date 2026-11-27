from decimal import Decimal
from unittest.mock import Mock

from app.services.fare_service import get_booking_fare


def _result(*, row=None, rows=None, scalar=None, one=None):
    result = Mock()
    result.mappings.return_value.first.return_value = row
    result.mappings.return_value.one.return_value = one
    result.scalars.return_value.all.return_value = rows
    result.scalar_one.return_value = scalar
    return result


def test_get_booking_fare_calculates_tax_rounding_and_passenger_totals() -> None:
    db = Mock()
    db.execute.side_effect = [
        _result(
            row={
                "train_id": 10,
                "train_type": "EXPRESS",
                "origin_sequence": 1,
                "destination_sequence": 3,
            }
        ),
        _result(rows=[100, 50]),
        _result(
            one={
                "route_distance_km": 500,
                "segment_count": 5,
            }
        ),
        _result(scalar=6),
        _result(
            row={
                "train_type_multiplier": Decimal("1.100"),
                "route_length_multiplier": Decimal("1.200"),
            }
        ),
        _result(
            row={
                "rate_per_km": Decimal("0.5000"),
                "minimum_base_fare": Decimal("20.00"),
                "reservation_fee": Decimal("10.00"),
                "superfast_charge": Decimal("5.00"),
                "gst_percent": Decimal("5.00"),
            }
        ),
    ]

    fare = get_booking_fare(
        db,
        train_run_id=42,
        from_station_id=1,
        to_station_id=3,
        compartment_type="Sleeper",
        passenger_count=2,
    )

    assert fare is not None
    assert fare["distance_km"] == 150
    assert fare["base_fare"] == Decimal("99.00")
    assert fare["gst_amount"] == Decimal("5.70")
    assert fare["per_passenger_total"] == Decimal("120")
    assert fare["rounding_amount"] == Decimal("0.30")
    assert fare["total_fare"] == Decimal("240")
    assert fare["passenger_count"] == 2


def test_get_booking_fare_rejects_zero_passengers_without_querying_database() -> None:
    db = Mock()

    fare = get_booking_fare(
        db,
        train_run_id=42,
        from_station_id=1,
        to_station_id=3,
        compartment_type="Sleeper",
        passenger_count=0,
    )

    assert fare is None
    db.execute.assert_not_called()
