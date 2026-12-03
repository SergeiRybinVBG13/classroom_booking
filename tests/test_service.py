from classroom_booking.service import calculate_booking_cost


def test_calculate_booking_cost_for_two_hours():
    assert calculate_booking_cost(2) == 400


def test_calculate_booking_cost_for_one_hours():
    assert calculate_booking_cost(1) == 200


def test_calculate_booking_cost_for_zero_hours():
    assert calculate_booking_cost(0) == 0


def test_calculate_booking_cost_for_negative_hours():
    assert calculate_booking_cost(-2) == 0
