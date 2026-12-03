import pytest
from classroom_booking.application import book_classroom


@pytest.mark.parametrize(
    "start, end, expected_duration, expected_cost",
    [
        (9, 10, 1, 200),
        (9, 12, 3, 600),
        (12, 15, 3, 600),
        (0, 24, 24, 4800),
    ],
)
def test_booking_modules_work_together(
    start, end, expected_duration, expected_cost
):
    result = book_classroom(start, end)

    assert result["success"] is True
    assert result["duration"] == expected_duration
    assert result["cost"] == expected_cost


@pytest.mark.parametrize(
    "start, end",
    [
        (12, 9),
        (-1, 5),
        (20, 25),
        (10, 10),
        (9.5, 12),
    ],
)
def test_invalid_booking_period_is_rejected(start, end):
    result = book_classroom(start, end)

    assert result["success"] is False
    assert "message" in result