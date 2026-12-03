from classroom_booking.booking_validation import is_valid_booking_period


def test_valid_booking_period():
    assert is_valid_booking_period(9, 12) is True
    assert is_valid_booking_period(0, 24) is True
    assert is_valid_booking_period(14, 18) is True


def test_invalid_booking_period():
    assert is_valid_booking_period(10, 10) is False
    assert is_valid_booking_period(12, 9) is False
    assert is_valid_booking_period(-1, 5) is False
    assert is_valid_booking_period(20, 25) is False


def test_non_integer_booking_period():
    assert is_valid_booking_period(9.5, 12) is False
    assert is_valid_booking_period("9", 12) is False
