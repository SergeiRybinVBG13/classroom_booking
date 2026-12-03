from classroom_booking.application import book_classroom


def test_normal_booking():
    result = book_classroom(9, 12)

    assert result["success"] is True
    assert result["duration"] == 3
    assert result["cost"] == 600


def test_one_hour_booking():
    result = book_classroom(10, 11)

    assert result["success"] is True
    assert result["cost"] == 200


def test_full_day_booking():
    result = book_classroom(0, 24)

    assert result["success"] is True
    assert result["duration"] == 24
    assert result["cost"] == 4800


def test_equal_hours():
    result = book_classroom(10, 10)

    assert result["success"] is False


def test_reversed_period():
    result = book_classroom(15, 9)

    assert result["success"] is False


def test_negative_start():
    result = book_classroom(-1, 5)

    assert result["success"] is False


def test_end_after_24():
    result = book_classroom(20, 25)

    assert result["success"] is False


def test_non_integer_hours():
    result = book_classroom(9.5, 12)

    assert result["success"] is False
