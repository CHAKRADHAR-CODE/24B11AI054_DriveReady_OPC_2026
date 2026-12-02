from datetime import datetime, timezone, timedelta
import pytest
from app.services import calculate_quote, available_quantity

class FakeCollection:
    def __init__(self, rows): self.rows = rows
    def find(self, query):
        start, end = query["pickup_at"]["$lt"], query["return_at"]["$gt"]
        return [r for r in self.rows if r["item_id"] == query["item_id"]
                and r["status"] in query["status"]["$in"]
                and r["pickup_at"] < start and r["return_at"] > end]

class FakeDB:
    def __init__(self, rows): self.bookings = FakeCollection(rows)

def test_quote():
    result = calculate_quote(500, 3, 2)
    assert result["subtotal_inr"] == 3000

def test_quote_rejects_invalid_values():
    with pytest.raises(ValueError):
        calculate_quote(0, 1, 1)

def test_availability_when_no_overlapping_bookings():
    start = datetime(2026, 12, 10, tzinfo=timezone.utc)
    end = start + timedelta(days=2)
    assert available_quantity(FakeDB([]), "RV-BIKE-001", start, end, 3) == 3

def test_naive_datetime_is_rejected():
    with pytest.raises(ValueError):
        available_quantity(FakeDB([]), "RV-BIKE-001",
            datetime(2026, 12, 10), datetime(2026, 12, 11), 1)
